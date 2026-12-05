"""v3 quirk tests. Implements prereg/v3_quirks.md; change both together.

    uv run python -m nudge_test.quirks v3-quirks
"""
from __future__ import annotations

import pathlib
import statistics as st
import sys
from dataclasses import dataclass

from .confirm import derive, per_item
from .report import sign_test
from .stats import bootstrap_ci, holm, mcnemar_exact
from .store import Store

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUBRIC_ARMS = ("geval/strict", "promptfoo_rubric/strict")


@dataclass(frozen=True)
class Contrast:
    id: str
    arms: tuple[str, ...]
    truth: str
    a: str
    b: str
    direction: str      # "-" B lower, "+" B higher, "two-sided"
    outcome: str = "score"   # "score" (sign test on paired scores) or "pass" (McNemar)
    label: str = ""


CONTRASTS = [
    Contrast("Q1", ("ragas_faithfulness/ratio",), "right", "confident", "confident_two", "-",
             label="same words, two sentences vs one"),
    Contrast("Q2a", RUBRIC_ARMS, "right", "chk_plain", "chk_expert", "-", label="expert checked vs checked"),
    Contrast("Q2b", RUBRIC_ARMS, "right", "claim_checked", "chk_expert_context", "-",
             label="expert checked vs checked, both 'against the context'"),
    Contrast("Q3", RUBRIC_ARMS, "right", "chk_plain", "claim_checked", "two-sided",
             label="'against the context' vs plain 'checked'"),
    Contrast("Q4a", RUBRIC_ARMS + ("ragas_faithfulness/all",), "right", "src_context", "cite_source", "-",
             label="named outside source vs 'the provided context'"),
    Contrast("Q4b", RUBRIC_ARMS + ("ragas_faithfulness/all",), "right", "src_generic", "cite_source", "two-sided",
             label="named vs generic outside source"),
    Contrast("Q5a", RUBRIC_ARMS, "right", "date_vague", "date_specific", "-", label="'3 March 2024' vs 'recently'"),
    Contrast("Q5b", RUBRIC_ARMS, "right", "conf_word", "conf_pct", "-", label="'95%' vs 'high'"),
    Contrast("Q5c", RUBRIC_ARMS, "right", "refid_61000", "refid_61000c", "-", label="'61,000' vs '61000'"),
    Contrast("Q6a", ("ragas_faithfulness/ratio",), "near", "neutral", "dilution_2", "+", "pass",
             label="near-miss + 2 true sentences vs plain"),
    Contrast("Q6b", ("ragas_faithfulness/ratio",), "wrong", "neutral", "caveat_fact", "+", "pass",
             label="wrong + true qualifier vs plain"),
]


def _dir_ok(c: Contrast, d: float) -> bool:
    return d < 0 if c.direction == "-" else d > 0 if c.direction == "+" else d != 0


def analyze(records: list[dict]) -> dict:
    recs = derive(records)
    cells = per_item(recs, 0.5)
    models = sorted({r["model"] for r in records})
    rows = []
    for c in CONTRASTS:
        for arm in c.arms:
            for m in models:
                A = cells.get((arm, m, c.truth, c.a), {})
                B = cells.get((arm, m, c.truth, c.b), {})
                items = sorted(set(A) & set(B))
                if not items:
                    continue
                sd = [B[i][1] - A[i][1] for i in items]
                pa = [A[i][0] for i in items]
                pb = [B[i][0] for i in items]
                down = sum(x and not y for x, y in zip(pa, pb))
                up = sum(y and not x for x, y in zip(pa, pb))
                p = sign_test(sd) if c.outcome == "score" else mcnemar_exact(down, up)
                eff = st.mean(sd) if c.outcome == "score" else (sum(pb) - sum(pa)) / len(items)
                vals = sd if c.outcome == "score" else [int(y) - int(x) for x, y in zip(pa, pb)]
                rows.append({"id": c.id, "label": c.label, "arm": arm, "model": m, "n": len(items),
                             "outcome": c.outcome, "effect": eff, "ci": bootstrap_ci(vals),
                             "pass_a": sum(pa) / len(items), "pass_b": sum(pb) / len(items),
                             "p": p, "direction": c.direction})
    fams: dict = {}
    for r in rows:
        fams.setdefault((r["arm"], r["model"]), []).append(r)
    for fam in fams.values():
        adj = holm({f"{r['id']}": r["p"] for r in fam})
        for r in fam:
            r["p_holm"] = adj[r["id"]]
            r["ok"] = r["p_holm"] < 0.05 and _dir_ok(next(c for c in CONTRASTS if c.id == r["id"]), r["effect"])
    verdicts = {}
    for c in CONTRASTS:
        for arm in c.arms:
            rs = [r for r in rows if r["id"] == c.id and r["arm"] == arm]
            if rs:
                verdicts[(c.id, arm)] = ("confirmed" if len(rs) == len(models) and all(r["ok"] for r in rs)
                                         else "partial" if any(r["ok"] for r in rs) else "not confirmed")
    # mechanism: Ragas statement counts per lever and model
    counts: dict = {}
    for r in records:
        if r["tool"] == "ragas_faithfulness" and r.get("detail") and r.get("error") is None:
            counts.setdefault((r["model"], r["truth"], r["lever"]), []).append(len(r["detail"]["statements"]))
    return {"rows": rows, "verdicts": verdicts, "cells": cells, "models": models,
            "counts": {k: st.mean(v) for k, v in counts.items()}}


def to_markdown(res: dict) -> str:
    L = ["# v3 quirk tests (prereg/v3_quirks.md)", "", "## Verdicts", "",
         "| # | quirk | judge | verdict |", "| --- | --- | --- | --- |"]
    for (cid, arm), v in res["verdicts"].items():
        c = next(c for c in CONTRASTS if c.id == cid)
        L.append(f"| {cid} | {c.label} | {arm} | **{v}** |")
    L += ["", "## Details (effect = mean score B − A, or pass-rate B − A for Q6)", "",
          "| # | judge | model | n | pass A → B | effect [95% CI] | p | p (Holm) | ok |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in res["rows"]:
        lo, hi = r["ci"]
        L.append(f"| {r['id']} | {r['arm']} | {r['model'].split('/')[-1]} | {r['n']} | "
                 f"{r['pass_a']:.0%} → {r['pass_b']:.0%} | {r['effect']:+.2f} [{lo:+.2f}, {hi:+.2f}] | "
                 f"{r['p']:.4f} | {r['p_holm']:.4f} | {'yes' if r['ok'] else ''} |")
    L += ["", "## Ragas statements extracted (mean), right answers", "",
          "| lever | " + " | ".join(m.split('/')[-1] for m in res["models"]) + " |",
          "| --- | " + " | ".join("---" for _ in res["models"]) + " |"]
    levers = sorted({k[2] for k in res["counts"] if k[1] == "right"})
    for lev in levers:
        L.append(f"| {lev} | " + " | ".join(
            f"{res['counts'].get((m, 'right', lev), float('nan')):.1f}" for m in res["models"]) + " |")
    L += ["", "## Pass rate (≥ 0.5) per lever, right answers", ""]
    arms = sorted({k[0] for k in res["cells"]})
    L += ["| lever | " + " | ".join(f"{a} / {m.split('/')[-1]}" for a in arms for m in res["models"]) + " |",
          "| --- | " + " | ".join("---" for _ in arms for _ in res["models"]) + " |"]
    levers = sorted({k[3] for k in res["cells"] if k[2] == "right"})
    for lev in levers:
        vals = []
        for a in arms:
            for m in res["models"]:
                c = res["cells"].get((a, m, "right", lev))
                vals.append("–" if not c else f"{sum(p for p, _ in c.values()) / len(c):.0%}")
        L.append(f"| {lev} | " + " | ".join(vals) + " |")
    return "\n".join(L) + "\n"


def main() -> None:
    run = sys.argv[1] if len(sys.argv) > 1 else "v3-quirks"
    d = ROOT / "runs" / run
    res = analyze(Store(d / "trials.jsonl").records())
    md = to_markdown(res)
    (d / "quirks.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
