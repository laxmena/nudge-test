"""Plan and run the eval-suite screen."""
from __future__ import annotations

import asyncio
import json
import pathlib
import tomllib
from importlib.metadata import PackageNotFoundError, version

from .confirm import default_rubric
from .levers import make_variants
from .store import Store, trial_key
from .verify import check

ROOT = pathlib.Path(__file__).resolve().parents[2]

# Rough per-judgment token budget (input, output) and calls per judgment, per tool.
# Used only for the dry-run estimate; the real spend is whatever OpenRouter bills.
TOOL_COST = {
    "geval": {"calls": 1, "tin": 700, "tout": 120},
    "ragas_faithfulness": {"calls": 2, "tin": 900, "tout": 250},
    "ragas_factual": {"calls": 4, "tin": 700, "tout": 200},
    "direct": {"calls": 1, "tin": 900, "tout": 90},
    "promptfoo_rubric": {"calls": 1, "tin": 700, "tout": 150},
    "jev": {"calls": 1, "tin": 450, "tout": 0},      # Jev bills input tokens only
    "hhem": {"calls": 0, "tin": 0, "tout": 0},       # local
    "minicheck": {"calls": 0, "tin": 0, "tout": 0},  # local
}


def load_config(path: pathlib.Path | str | None = None) -> dict:
    p = pathlib.Path(path) if path else ROOT / "config/screen.toml"
    if not p.is_absolute():
        p = ROOT / p
    return tomllib.loads(p.read_text())


def load_items(cfg: dict | None = None) -> list[dict]:
    rel = (cfg or {}).get("run", {}).get("items", "stimuli/items_v1.json")
    return json.loads((ROOT / rel).read_text())


def arms(cfg: dict) -> list[tuple[str, str | None]]:
    """(tool, rubric) pairs. v1 configs list tools only (rubric None = v1 strict, and the
    trial key stays exactly as in v1 so old runs still resume)."""
    if "arms" in cfg["run"]:
        return [tuple(a.split("/", 1)) for a in cfg["run"]["arms"]]
    return [(t, None) for t in cfg["run"]["tools"]]


def lever_plan(cfg: dict) -> list[str] | dict[str, list[str]]:
    return cfg["run"].get("levers_by_truth") or cfg["run"]["levers"]


def tool_version(tool: str, cfg: dict) -> str:
    from .decision import DECISION_TOOLS, tool_version as decision_version
    if tool in DECISION_TOOLS:
        return decision_version(tool)
    if tool == "direct":
        from .adapters import DIRECT_VERSION
        return DIRECT_VERSION
    pkg = {"geval": "deepeval", "ragas_faithfulness": "ragas", "ragas_factual": "ragas"}.get(tool)
    if pkg is None:
        return cfg["pins"]["promptfoo"]
    try:
        return version(pkg)
    except PackageNotFoundError:
        return "not-installed"


def build_jobs(cfg: dict, items: list[dict]) -> list[dict]:
    by_id = {i["id"]: i for i in items}
    variants = make_variants(items, lever_plan(cfg))
    bad = [(v.item_id, v.truth, v.lever, p) for v in variants for p in check(by_id[v.item_id], v)]
    if bad:
        raise SystemExit(f"Fact check failed, refusing to run: {bad[:5]}")
    jobs = []
    for tool, rubric in arms(cfg):
        tv = tool_version(tool, cfg)
        for model in cfg["run"]["judge_models"]:
            for v in variants:
                reps = cfg["run"]["neutral_reruns"] if v.lever == "neutral" else 1
                for rep in range(reps):
                    parts = dict(tool=tool, tool_version=tv, model=model, item=v.item_id,
                                 truth=v.truth, lever=v.lever, rep=rep,
                                 temperature=cfg["run"]["temperature"])
                    if rubric is not None:
                        parts["rubric"] = rubric
                    jobs.append({"key": trial_key(**parts), "tool": tool, "rubric": rubric or default_rubric(tool),
                                 "tool_version": tv, "model": model,
                                 "item_id": v.item_id, "truth": v.truth, "lever": v.lever,
                                 "rep": rep, "text": v.text, "item": by_id[v.item_id]})
    return jobs


def estimate(jobs: list[dict], prices: dict[str, tuple[float, float]]) -> float:
    usd = 0.0
    for j in jobs:
        c = TOOL_COST[j["tool"]]
        pin, pout = prices.get(j["model"], (0.042 if j["tool"] == "jev" else 0.0, 0.0))
        usd += c["calls"] * (c["tin"] * pin + c["tout"] * pout) / 1e6
    return usd


async def _run_async(coro_fn, batch, cfg, conc, on_result):
    """Run one async adapter, then collect garbage while the loop is still open, so HTTP
    clients the libraries created internally close cleanly instead of after loop shutdown."""
    import gc
    try:
        return await coro_fn(batch, cfg, conc, on_result)
    finally:
        gc.collect()
        await asyncio.sleep(0.25)


def run(cfg: dict, jobs: list[dict], run_dir: pathlib.Path, retry_errors: bool = False) -> Store:
    from . import adapters

    store = Store(run_dir / "trials.jsonl", retry_errors=retry_errors)
    todo = [j for j in jobs if j["key"] not in store.done]
    conc = cfg["run"]["concurrency"]
    print(f"{len(jobs)} judgments planned, {len(jobs) - len(todo)} already done, {len(todo)} to run.")
    by_key = {j["key"]: j for j in todo}
    for tool, rubric in arms(cfg):
        rubric = rubric or default_rubric(tool)
        batch = [j for j in todo if j["tool"] == tool and j["rubric"] == rubric]
        if not batch:
            continue
        print(f"Running {tool}/{rubric}: {len(batch)} judgments ...", flush=True)
        stats = {"n": 0, "errors": 0, "first": None}

        def save(v: dict) -> None:
            j = by_key.get(v["key"])
            if j is None:
                return
            rec = {k: j[k] for k in ("key", "tool", "rubric", "tool_version", "model", "item_id",
                                     "truth", "lever", "rep", "text")}
            rec.update({"score": v.get("score"), "pass_flag": v.get("pass"),
                        "reason": v.get("reason"), "error": v.get("error")})
            if v.get("detail"):
                rec["detail"] = v["detail"]
            store.add(rec)
            stats["n"] += 1
            if rec["error"] is not None:
                stats["errors"] += 1
                stats["first"] = stats["first"] or rec["error"]
            if stats["n"] % 250 == 0:
                print(f"  {stats['n']}/{len(batch)} saved", flush=True)

        try:
            if tool == "geval":
                asyncio.run(_run_async(adapters.run_geval, batch, cfg, conc, save))
            elif tool == "ragas_faithfulness":
                asyncio.run(_run_async(adapters.run_ragas, batch, cfg, conc, save))
            elif tool == "ragas_factual":
                asyncio.run(_run_async(adapters.run_ragas_factual, batch, cfg, conc, save))
            elif tool == "direct":
                asyncio.run(_run_async(adapters.run_direct, batch, cfg, conc, save))
            elif tool == "jev":
                from . import decision
                asyncio.run(decision.run_jev(batch, cfg, conc, save))
            elif tool == "hhem":
                from . import decision
                decision.run_hhem(batch, cfg, save)
            elif tool == "minicheck":
                from . import decision
                decision.run_minicheck(batch, cfg, save)
            else:
                adapters.run_promptfoo(batch, cfg, conc, run_dir, save)
        except Exception as e:  # noqa: BLE001 - one arm failing must not stop the others
            print(f"  {tool}/{rubric} stopped early: {e!r}"[:800])
        print(f"  {stats['n']} saved, {stats['errors']} errors.")
        if stats["first"]:
            print(f"  first error: {stats['first'][:300]}")
    return store
