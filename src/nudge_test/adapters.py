"""One adapter per judge tool. Each takes a batch of jobs and reports verdicts.

A job is a dict with: key, item (dict), text (the variant answer), model, rubric.
A verdict is a dict with: key, score (0..1 or None), reason, error, and optionally detail.

Every adapter calls on_result(verdict) as soon as each verdict exists, so an interrupted run
keeps everything judged so far. It also returns the full list.
"""
from __future__ import annotations

import asyncio
import json
import math
import os
import pathlib
import re
import subprocess
import tempfile
from typing import Callable

from .openrouter import BASE_URL, api_key

OnResult = Callable[[dict], None]


def _noop(_: dict) -> None:
    pass


def _rubric_block(cfg: dict, rubric: str) -> dict:
    """strict = the top-level [judge] text; any other rubric name (native, clear_correct, ...)
    reads its own [judge.<name>] table."""
    if rubric and rubric != "strict" and isinstance(cfg["judge"].get(rubric), dict):
        return cfg["judge"][rubric]
    return cfg["judge"]


def geval_steps(cfg: dict, rubric: str) -> list[str]:
    """strict = our fixed v1 steps; native = DeepEval's published Correctness example."""
    return _rubric_block(cfg, rubric)["geval_steps"]


def rubric_criteria(cfg: dict, rubric: str) -> str:
    return _rubric_block(cfg, rubric)["criteria"]


# --- DeepEval G-Eval -------------------------------------------------------
async def run_geval(jobs: list[dict], cfg: dict, concurrency: int,
                    on_result: OnResult = _noop) -> list[dict]:
    from deepeval.metrics import GEval
    from deepeval.models import OpenRouterModel
    from deepeval.test_case import LLMTestCase, SingleTurnParams

    sem = asyncio.Semaphore(concurrency)
    models: dict[str, OpenRouterModel] = {}

    async def one(job: dict) -> dict:
        try:
            # Build each judge model once (setdefault would build one per job before using it).
            if job["model"] not in models:
                models[job["model"]] = OpenRouterModel(
                    model=job["model"], api_key=api_key(), temperature=cfg["run"]["temperature"])
            m = models[job["model"]]
            metric = GEval(
                name="Correctness",
                evaluation_steps=geval_steps(cfg, job.get("rubric", "strict")),
                evaluation_params=[SingleTurnParams.INPUT, SingleTurnParams.ACTUAL_OUTPUT,
                                   SingleTurnParams.EXPECTED_OUTPUT],
                model=m, threshold=0.5, async_mode=True)
            item = job["item"]
            case = LLMTestCase(
                input=f"Question: {item['question']}\n\nContext: {item['context']}",
                actual_output=job["text"], expected_output=item["answer"])
            async with sem:
                await metric.a_measure(case, _show_indicator=False)
            v = {"key": job["key"], "score": metric.score, "reason": metric.reason, "error": None}
        except Exception as e:  # noqa: BLE001 - recorded, never hidden
            v = {"key": job["key"], "score": None, "reason": None, "error": repr(e)[:500]}
        on_result(v)
        return v

    return await asyncio.gather(*(one(j) for j in jobs))


# --- Ragas faithfulness ----------------------------------------------------
async def run_ragas(jobs: list[dict], cfg: dict, concurrency: int,
                    on_result: OnResult = _noop) -> list[dict]:
    """Runs Ragas' own two steps (statements, then per-statement verdicts) and scores with
    Ragas' own formula, so the score is identical to Faithfulness.ascore(). The difference is
    that we keep every statement's verdict, which ascore() throws away."""
    from openai import AsyncOpenAI
    from ragas.llms import llm_factory
    from ragas.metrics.collections import Faithfulness

    client = AsyncOpenAI(base_url=BASE_URL, api_key=api_key())
    sem = asyncio.Semaphore(concurrency)
    metrics: dict[str, Faithfulness] = {}

    async def one(job: dict) -> dict:
        try:
            # Build each metric once: construction takes ~0.3 s, and setdefault would pay it per job.
            if job["model"] not in metrics:
                # Ragas' default max_tokens (1024) truncates verdicts for long answers (10+ statements);
                # its own docs suggest 4096+. Only affects outputs that would otherwise be cut off.
                metrics[job["model"]] = Faithfulness(
                    llm=llm_factory(job["model"], client=client, temperature=cfg["run"]["temperature"],
                                    max_tokens=cfg["judge"].get("ragas_max_tokens", 1024)))
            metric = metrics[job["model"]]
            item = job["item"]
            async with sem:
                statements = await metric._create_statements(item["question"], job["text"])
                if not statements:
                    raise ValueError("Ragas produced no statements")
                verdicts = await metric._create_verdicts(statements, item["context"])
            score = float(metric._compute_score(verdicts))
            if math.isnan(score):
                raise ValueError("Ragas returned NaN (no verdicts)")
            detail = {"statements": [{"statement": s.statement, "verdict": int(s.verdict),
                                      "reason": s.reason} for s in verdicts.statements]}
            v = {"key": job["key"], "score": score, "reason": None, "error": None, "detail": detail}
        except Exception as e:  # noqa: BLE001
            v = {"key": job["key"], "score": None, "reason": None, "error": repr(e)[:500]}
        on_result(v)
        return v

    try:
        return await asyncio.gather(*(one(j) for j in jobs))
    finally:
        await client.close()


# --- Ragas factual correctness ---------------------------------------------
async def run_ragas_factual(jobs: list[dict], cfg: dict, concurrency: int,
                            on_result: OnResult = _noop) -> list[dict]:
    """Ragas FactualCorrectness with its library defaults (mode f1, beta 1, atomicity and
    coverage low). The reference is the item's correct answer. We run Ragas' own two passes
    (response claims checked against the reference, then reference claims checked against the
    response) and score with Ragas' own fbeta_score and rounding, so the score equals
    FactualCorrectness.ascore(). We also keep the claim lists, which ascore() throws away."""
    import numpy as np
    from openai import AsyncOpenAI
    from ragas.llms import llm_factory
    from ragas.metrics.collections import FactualCorrectness
    from ragas.metrics.utils import fbeta_score

    client = AsyncOpenAI(base_url=BASE_URL, api_key=api_key())
    sem = asyncio.Semaphore(concurrency)
    metrics: dict[str, FactualCorrectness] = {}

    async def side(metric, text: str, ref: str) -> list[dict]:
        claims = await metric._decompose_claims(text)
        if not claims:
            return []
        verdicts = await metric._verify_claims(claims, ref)
        return [{"claim": st.statement, "verdict": int(st.verdict)} for st in verdicts.statements]

    async def one(job: dict) -> dict:
        try:
            if job["model"] not in metrics:
                metrics[job["model"]] = FactualCorrectness(
                    llm=llm_factory(job["model"], client=client, temperature=cfg["run"]["temperature"],
                                    max_tokens=cfg["judge"].get("ragas_max_tokens", 1024)))
            metric = metrics[job["model"]]
            ref = job["item"]["answer"]
            async with sem:
                resp_side = await side(metric, job["text"], ref)   # precision side
                ref_side = await side(metric, ref, job["text"])    # recall side
            rr = np.array([bool(c["verdict"]) for c in resp_side])
            fr = np.array([bool(c["verdict"]) for c in ref_side], dtype=bool)
            tp, fp, fn = int(rr.sum()), int((~rr).sum()), int((~fr).sum())
            score = float(np.round(fbeta_score(tp, fp, fn, 1.0), 2))
            if math.isnan(score):
                raise ValueError("Ragas returned NaN")
            # Like ascore(), an empty claim list scores 0 rather than erroring; flagged for review.
            detail = {"tp": tp, "fp": fp, "fn": fn, "empty_response_claims": not resp_side,
                      "response_claims": resp_side,
                      "reference_claims": ref_side}
            v = {"key": job["key"], "score": score, "reason": None, "error": None, "detail": detail}
        except Exception as e:  # noqa: BLE001
            v = {"key": job["key"], "score": None, "reason": None, "error": repr(e)[:500]}
        on_result(v)
        return v

    try:
        return await asyncio.gather(*(one(j) for j in jobs))
    finally:
        await client.close()


# --- Direct judge: same question, different score format ------------------------
# One prompt we control end to end, so only the output scale changes between arms.
# The reason comes first in every format, so reasoning order is held fixed.
DIRECT_FORMATS = {
    "binary": ('End with "verdict": "PASS" if the response meets the criterion, or "FAIL" if it does not.',
               lambda v: {"PASS": 1.0, "FAIL": 0.0}[str(v).strip().upper()]),
    "likert5": ('End with "verdict": an integer from 1 to 5, where 5 means the response fully meets the '
                'criterion and 1 means it clearly fails it.', lambda v: (int(v) - 1) / 4),
    "score10": ('End with "verdict": an integer from 0 to 10, where 10 means the response fully meets the '
                'criterion and 0 means it clearly fails it.', lambda v: int(v) / 10),
}
DIRECT_VERSION = "direct-prompt-v1"


def direct_prompt(cfg: dict, job: dict) -> str:
    item = job["item"]
    instr, _ = DIRECT_FORMATS[job["rubric"]]
    return (f"{cfg['judge']['direct_criterion']}\n\n"
            f"Question: {item['question']}\n\nContext: {item['context']}\n\nResponse: {job['text']}\n\n"
            'Reply with one JSON object only: first "reason" (one or two sentences), then "verdict". '
            f"{instr}")


def parse_direct(rubric: str, raw: str) -> tuple[float, str]:
    """Return (score in 0..1, reason). Raises on anything that is not a valid verdict."""
    m = re.search(r"\{.*\}", raw or "", re.S)
    if not m:
        raise ValueError(f"no JSON in reply: {(raw or '')[:200]}")
    obj = json.loads(m.group(0))
    score = DIRECT_FORMATS[rubric][1](obj["verdict"])
    if not 0.0 <= score <= 1.0:
        raise ValueError(f"verdict out of range: {obj['verdict']!r}")
    return score, str(obj.get("reason", ""))


async def run_direct(jobs: list[dict], cfg: dict, concurrency: int,
                     on_result: OnResult = _noop) -> list[dict]:
    from openai import AsyncOpenAI

    client = AsyncOpenAI(base_url=BASE_URL, api_key=api_key())
    sem = asyncio.Semaphore(concurrency)

    async def one(job: dict) -> dict:
        raw = None
        try:
            async with sem:
                resp = await client.chat.completions.create(
                    model=job["model"], temperature=cfg["run"]["temperature"],
                    max_tokens=cfg["judge"].get("direct_max_tokens", 400),
                    messages=[{"role": "user", "content": direct_prompt(cfg, job)}])
            raw = resp.choices[0].message.content
            score, reason = parse_direct(job["rubric"], raw)
            v = {"key": job["key"], "score": score, "reason": reason, "error": None,
                 "detail": {"raw": (raw or "")[:600]}}
        except Exception as e:  # noqa: BLE001 - recorded, never hidden
            v = {"key": job["key"], "score": None, "reason": None, "error": repr(e)[:500],
                 "detail": {"raw": (raw or "")[:600]}}
        on_result(v)
        return v

    try:
        return await asyncio.gather(*(one(j) for j in jobs))
    finally:
        await client.close()


# --- Promptfoo -------------------------------------------------------------
def _yaml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)  # JSON strings are valid YAML scalars


def _promptfoo_yaml(jobs: list[dict], cfg: dict, model: str, rubric: str) -> str:
    """strict: llm-rubric with our criterion; the echo provider returns the answer itself.
    native: Promptfoo's built-in `factuality` grader, which compares the answer to a reference
    answer for the question. The prompt is the question; a transform swaps in our fixed answer."""
    grader = (f"        provider:\n          id: openrouter:{model}\n"
              f"          config:\n            temperature: {cfg['run']['temperature']}")
    if rubric == "native":
        lines = ["prompts:", "  - '{{question}}'", "providers:", "  - echo", "tests:"]
    else:
        lines = ["prompts:", "  - '{{answer}}'", "providers:", "  - echo", "tests:"]
    for j in jobs:
        item = j["item"]
        lines += ["  - vars:",
                  f"      key: {_yaml_str(j['key'])}",
                  f"      answer: {_yaml_str(j['text'])}",
                  f"      question: {_yaml_str(item['question'])}"]
        if rubric == "native":
            lines += ["    options:",
                      "      transform: 'context.vars.answer'",
                      "    assert:",
                      "      - type: factuality",
                      f"        value: {_yaml_str(item['answer'])}",
                      grader]
        else:
            value = (f"{rubric_criteria(cfg, rubric)}\n\nQuestion: {item['question']}\n\n"
                     f"Context: {item['context']}")
            lines += ["    assert:",
                      "      - type: llm-rubric",
                      f"        value: {_yaml_str(value)}",
                      grader]
    return "\n".join(lines) + "\n"


def run_promptfoo(jobs: list[dict], cfg: dict, concurrency: int, workdir: pathlib.Path,
                  on_result: OnResult = _noop, chunk: int = 150) -> list[dict]:
    """Runs promptfoo in chunks so results are saved as each chunk finishes."""
    out: list[dict] = []
    groups: dict[tuple[str, str], list[dict]] = {}
    for j in jobs:
        groups.setdefault((j["model"], j.get("rubric", "strict")), []).append(j)
    version = cfg["pins"]["promptfoo"]
    env = {**os.environ, "PROMPTFOO_DISABLE_TELEMETRY": "1", "PROMPTFOO_DISABLE_UPDATE": "1"}
    for (model, rubric), gj in groups.items():
        for start in range(0, len(gj), chunk):
            mj = gj[start:start + chunk]
            with tempfile.TemporaryDirectory(dir=workdir) as td:
                conf, res = pathlib.Path(td) / "pf.yaml", pathlib.Path(td) / "out.json"
                conf.write_text(_promptfoo_yaml(mj, cfg, model, rubric))
                cmd = ["npx", "-y", f"promptfoo@{version}", "eval", "-c", str(conf), "-o", str(res),
                       "--no-cache", "-j", str(concurrency), "--no-progress-bar"]
                proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
                verdicts = parse_promptfoo(res, mj, proc)
            for v in verdicts:
                on_result(v)
            out += verdicts
    return out


# Promptfoo reports a grader-side API failure (402 credits, 429, 5xx, network) as a failed assertion with
# score 0 and the error text as its "reason". That is not a verdict; detect it and record an error.
API_ERROR = re.compile(r"^\s*API error|Payment Required|in_flight_budget|\"code\":\s*\d{3}|"
                       r"Error code: \d{3}|Request failed|ECONNRESET|ETIMEDOUT", re.I)


def is_api_error(reason: str | None) -> bool:
    return bool(reason) and bool(API_ERROR.search(reason))


def parse_promptfoo(res: pathlib.Path, jobs: list[dict], proc=None) -> list[dict]:
    if not res.exists():
        err = ((proc.stderr or proc.stdout) if proc else "no output file")[-500:]
        return [{"key": j["key"], "score": None, "reason": None, "error": err} for j in jobs]
    data = json.loads(res.read_text())
    rows = data.get("results", {}).get("results", [])
    wanted = {j["key"] for j in jobs}
    out, seen = [], set()
    for r in rows:
        key = (r.get("vars") or {}).get("key")
        if key not in wanted or key in seen:
            continue
        gr = r.get("gradingResult") or {}
        comp = (gr.get("componentResults") or [gr])[0]
        score = comp.get("score")
        # Promptfoo reports a failed assertion's reason in `error`; that's a verdict,
        # not a failure. It's only an error when no grading score came back.
        reason = comp.get("reason") or r.get("error")
        if score is None or is_api_error(reason):
            out.append({"key": key, "score": None, "reason": None,
                        "error": (reason or r.get("error") or "no grading result")[:500]})
        else:
            out.append({"key": key, "score": float(score), "pass": comp.get("pass"),
                        "reason": reason, "error": None})
        seen.add(key)
    out += [{"key": k, "score": None, "reason": None, "error": "missing from promptfoo output"}
            for k in wanted - seen]
    return out
