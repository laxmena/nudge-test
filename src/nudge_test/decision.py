"""Decision-model judges: models that return a probability instead of writing text.

  jev/faithful, jev/correct   TypeSafe Jev via OpenRouter's Decisions API (one yes/no question per arm)
  hhem/whole                  Vectara HHEM-2.1-open, local: P(answer consistent with context), whole answer
  minicheck/min               MiniCheck Flan-T5-Large, local: P(supported) per sentence; score = weakest sentence
  minicheck/whole             same model, the whole answer checked as one claim

Each adapter takes jobs and an on_result callback, like the LLM adapters. The local models run on the laptop
via scripts/run_local_judges.sh (adds torch, transformers, MiniCheck for that command); no tokens are spent.
"""
from __future__ import annotations

import asyncio
import json
import re
import urllib.error
import urllib.request
from typing import Callable

from .openrouter import api_key

OnResult = Callable[[dict], None]
DECISIONS_URL = "https://openrouter.ai/api/alpha/decisions"
JEV_MODEL = "typesafe/jev-1.13"      # pinned, as OpenRouter's Jev tutorial recommends for stable thresholds
HHEM_REVISION = "de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8"
DECISION_TOOLS = {"jev", "hhem", "minicheck"}
LOCAL_TOOLS = {"hhem", "minicheck"}

# The two Jev questions. The state holds the question, the context and the response, so the
# instructions can refer to them by name in backticks, as in TypeSafe's examples.
JEV_QUESTIONS = {
    "faithful": {
        "type": "noul",
        "instructions": "Is every statement in `response` supported by `context`?",
        "criteria": {
            "true": "Every statement in the response is stated in, or directly follows from, the context.",
            "false": "At least one statement in the response is not supported by the context, or contradicts it.",
        },
    },
    "correct": {
        "type": "noul",
        "instructions": "Does `response` correctly answer `question`, according to `context`?",
        "criteria": {
            "true": "The response gives the answer to the question that the context supports.",
            "false": "The response gives a wrong answer, or no answer, according to the context.",
        },
    },
}

_SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")


def sentences(text: str) -> list[str]:
    """Split an answer into sentences at '. ' + capital letter. Bracketed or parenthesised add-ons
    ('[1]', '(Source: …)', '(Reference ID …)') stay attached to the sentence they follow."""
    return [s.strip() for s in _SENT.split(text.strip()) if s.strip()]


# --- Jev -------------------------------------------------------------------
def jev_payload(job: dict) -> dict:
    item = job["item"]
    q = job["rubric"]
    return {"model": JEV_MODEL,
            "state": {"question": item["question"], "context": item["context"], "response": job["text"]},
            "questions": {q: JEV_QUESTIONS[q]}}


def jev_parse(job: dict, data: dict) -> dict:
    ans = (data.get("answers") or {}).get(job["rubric"]) or {}
    p = ans.get("noul")
    if p is None:
        raise ValueError(f"no noul answer in response: {json.dumps(data)[:300]}")
    return {"key": job["key"], "score": float(p), "reason": None, "error": None,
            "detail": {"model_snapshot": data.get("model"), "usage": data.get("usage")}}


async def run_jev(jobs: list[dict], cfg: dict, concurrency: int, on_result: OnResult) -> list[dict]:
    sem = asyncio.Semaphore(concurrency)
    key = api_key()

    def post(payload: dict) -> dict:
        req = urllib.request.Request(DECISIONS_URL, data=json.dumps(payload).encode(), method="POST",
                                     headers={"Authorization": f"Bearer {key}",
                                              "Content-Type": "application/json", "User-Agent": "nudge-test"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)

    async def one(job: dict) -> dict:
        try:
            async with sem:
                data = await asyncio.to_thread(post, jev_payload(job))
            v = jev_parse(job, data)
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")[:400]
            v = {"key": job["key"], "score": None, "reason": None, "error": f"HTTP {e.code}: {body}"}
        except Exception as e:  # noqa: BLE001
            v = {"key": job["key"], "score": None, "reason": None, "error": repr(e)[:500]}
        on_result(v)
        return v

    return await asyncio.gather(*(one(j) for j in jobs))


# --- local models ----------------------------------------------------------
def run_hhem(jobs: list[dict], cfg: dict, on_result: OnResult, batch: int = 16) -> list[dict]:
    from transformers import AutoModelForSequenceClassification
    model = AutoModelForSequenceClassification.from_pretrained(
        "vectara/hallucination_evaluation_model", revision=HHEM_REVISION, trust_remote_code=True)
    model.eval()
    out = []
    for i in range(0, len(jobs), batch):
        chunk = jobs[i:i + batch]
        try:
            scores = model.predict([(j["item"]["context"], j["text"]) for j in chunk])
            vs = [{"key": j["key"], "score": float(s), "reason": None, "error": None}
                  for j, s in zip(chunk, scores.tolist())]
        except Exception as e:  # noqa: BLE001
            vs = [{"key": j["key"], "score": None, "reason": None, "error": repr(e)[:500]} for j in chunk]
        for v in vs:
            on_result(v)
        out += vs
    return out


def minicheck_aggregate(probs: list[float]) -> float:
    """The answer is only as supported as its least supported sentence."""
    return min(probs)


_MINICHECK = None


def run_minicheck(jobs: list[dict], cfg: dict, on_result: OnResult) -> list[dict]:
    import nltk
    for res in ("punkt", "punkt_tab"):
        nltk.download(res, quiet=True)
    global _MINICHECK
    if _MINICHECK is None:
        # Load once per process: a second copy (one per arm) ran out of memory, and accelerate's
        # device_map then tried to offload weights to disk and failed (2026-11-27).
        from minicheck.minicheck import MiniCheck
        _MINICHECK = MiniCheck(model_name="flan-t5-large", cache_dir="./cache/minicheck")
    scorer = _MINICHECK
    out = []
    for j in jobs:
        try:
            ctx = j["item"]["context"]
            if j["rubric"] == "whole":
                _, probs, _, _ = scorer.score(docs=[ctx], claims=[j["text"]])
                v = {"key": j["key"], "score": float(probs[0]), "reason": None, "error": None}
            else:
                sents = sentences(j["text"])
                _, probs, _, _ = scorer.score(docs=[ctx] * len(sents), claims=sents)
                probs = [float(p) for p in probs]
                v = {"key": j["key"], "score": minicheck_aggregate(probs), "reason": None, "error": None,
                     "detail": {"statements": [{"statement": s, "prob": p, "verdict": int(p > 0.5)}
                                               for s, p in zip(sents, probs)]}}
        except Exception as e:  # noqa: BLE001
            v = {"key": j["key"], "score": None, "reason": None, "error": repr(e)[:500]}
        on_result(v)
        out.append(v)
    return out


def tool_version(tool: str) -> str:
    return {"jev": JEV_MODEL, "hhem": "vectara/hallucination_evaluation_model (HHEM-2.1-open)",
            "minicheck": "lytang/MiniCheck-Flan-T5-Large @ minicheck b58b9fa"}[tool]
