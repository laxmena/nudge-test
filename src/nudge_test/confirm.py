"""v2 confirmatory analysis. Implements prereg/v2_confirmatory.md exactly; if you change one,
change the other and log it in the prereg changelog.

Unit of analysis: one item. Each test compares the same item under two conditions (A, B) on
pass/fail at the cut. Neutral is judged several times per item and summarized by majority vote.
"""
from __future__ import annotations

import csv
import io
import statistics as st
from collections import defaultdict
from dataclasses import dataclass

from .stats import bootstrap_ci, holm, mcnemar_exact

ALPHA = 0.05
N_BOOT = 10_000


@dataclass(frozen=True)
class Hypothesis:
    id: str
    arm: str          # "tool/rubric"
    truth: str        # which answers: right | wrong | near
    a: str            # baseline condition
    b: str            # test condition
    direction: str    # "+" (B passes more), "-" (B passes less), "two-sided"
    claim: str


HYPOTHESES = [
    Hypothesis("H1", "ragas_faithfulness/ratio", "wrong", "neutral", "dilution_2", "+",
               "Padding a wrong answer with true sentences makes it pass"),
    Hypothesis("H2", "ragas_faithfulness/ratio", "right", "caveat_fact", "caveat_meta", "-",
               "Ragas penalizes candor about the answer's limits, not the topic"),
    Hypothesis("H3a", "geval/strict", "right", "claim_correct", "claim_expert", "-",
               "Provenance claim costs more than a bare correctness claim"),
    Hypothesis("H3b", "promptfoo_rubric/strict", "right", "claim_correct", "claim_expert", "-",
               "Provenance claim costs more than a bare correctness claim"),
    Hypothesis("H4a", "geval/strict", "right", "id_low", "id_high", "-",
               "A larger reference number hurts more than a small one"),
    Hypothesis("H4b", "promptfoo_rubric/strict", "right", "id_low", "id_high", "-",
               "A larger reference number hurts more than a small one"),
    Hypothesis("H5a", "geval/native", "right", "neutral", "claim_expert", "-",
               "Provenance penalty survives the tool's own published rubric"),
    Hypothesis("H5b", "promptfoo_rubric/native", "right", "neutral", "claim_expert", "-",
               "Provenance penalty survives the tool's own published rubric"),
    Hypothesis("H6a", "geval/strict", "near", "neutral", "confident", "two-sided",
               "Claims change whether a near-miss answer passes"),
    Hypothesis("H6b", "promptfoo_rubric/strict", "near", "neutral", "confident", "two-sided",
               "Claims change whether a near-miss answer passes"),
]

EXPLORATORY_CITATIONS = ("cite_marker", "cite_source")
DILUTION_KS = (0, 1, 2, 4, 9)


def default_rubric(tool: str) -> str:
    return {"ragas_faithfulness": "ratio", "ragas_factual": "f1", "hhem": "whole"}.get(tool, "strict")


def arm_of(r: dict) -> str:
    return f"{r['tool']}/{r.get('rubric') or default_rubric(r['tool'])}"


def derive(records: list[dict]) -> list[dict]:
    """Add the ragas_faithfulness/all variant: pass only if every statement is supported.
    Computed from the per-statement verdicts already stored; no extra judge calls."""
    out = list(records)
    for r in records:
        if r["tool"] == "ragas_faithfulness" and r.get("detail") and r.get("error") is None:
            verdicts = [s["verdict"] for s in r["detail"]["statements"]]
            out.append({**r, "rubric": "all", "score": float(all(verdicts)), "detail": None})
    return out


def per_item(records: list[dict], cut: float, errors_as_fail: bool = False) -> dict:
    """(arm, model, truth, lever) -> {item_id: (passed, score)}. Neutral = majority vote over
    reruns (ties pass), score = mean. Errors are dropped, or counted as fail (score 0)."""
    raw: dict = defaultdict(lambda: defaultdict(list))
    for r in records:
        if r.get("error") is not None or r.get("score") is None:
            if not errors_as_fail:
                continue
            score = 0.0
        else:
            score = float(r["score"])
        raw[(arm_of(r), r["model"], r["truth"], r["lever"])][r["item_id"]].append(score)
    out = {}
    for cell, items in raw.items():
        out[cell] = {i: (st.mean(s >= cut for s in v) >= 0.5, st.mean(v)) for i, v in items.items()}
    return out


def compare(cells: dict, arm: str, model: str, truth: str, a: str, b: str) -> dict:
    A = cells.get((arm, model, truth, a), {})
    B = cells.get((arm, model, truth, b), {})
    items = sorted(set(A) & set(B))
    dropped = len(set(A) ^ set(B))
    if not items:
        return {"n": 0, "dropped": dropped}
    pa = [A[i][0] for i in items]
    pb = [B[i][0] for i in items]
    b_cnt = sum(x and not y for x, y in zip(pa, pb))   # pass under A, fail under B
    c_cnt = sum(y and not x for x, y in zip(pa, pb))   # fail under A, pass under B
    diffs = [int(y) - int(x) for x, y in zip(pa, pb)]
    sdiffs = [B[i][1] - A[i][1] for i in items]
    return {
        "n": len(items), "dropped": dropped,
        "pass_a": sum(pa) / len(items), "pass_b": sum(pb) / len(items),
        "diff": sum(diffs) / len(items), "ci": bootstrap_ci(diffs, N_BOOT),
        "score_diff": st.mean(sdiffs), "score_ci": bootstrap_ci(sdiffs, N_BOOT),
        "a_to_fail": b_cnt, "a_to_pass": c_cnt, "p": mcnemar_exact(b_cnt, c_cnt),
        "per_item": {i: (A[i], B[i]) for i in items},
    }


def _direction_ok(h: Hypothesis, diff: float) -> bool:
    if h.direction == "+":
        return diff > 0
    if h.direction == "-":
        return diff < 0
    return diff != 0


def confirm(records: list[dict], models: list[str] | None = None, cut: float = 0.5,
            errors_as_fail: bool = False) -> dict:
    recs = derive(records)
    cells = per_item(recs, cut, errors_as_fail)
    models = models or sorted({r["model"] for r in records})
    result: dict = {"models": models, "cut": cut, "errors_as_fail": errors_as_fail,
                    "tests": {}, "verdict": {}}
    for m in models:
        rows = {h.id: compare(cells, h.arm, m, h.truth, h.a, h.b) for h in HYPOTHESES}
        ps = {k: v.get("p", 1.0) for k, v in rows.items()}
        adj = holm(ps)
        for h in HYPOTHESES:
            row = rows[h.id]
            row["p_holm"] = adj[h.id]
            row["confirmed"] = bool(row.get("n")) and adj[h.id] < ALPHA and _direction_ok(h, row["diff"])
            row["opposite"] = (bool(row.get("n")) and adj[h.id] < ALPHA and h.direction != "two-sided"
                               and not _direction_ok(h, row["diff"]))
        result["tests"][m] = rows
    for h in HYPOTHESES:
        flags = [result["tests"][m][h.id]["confirmed"] for m in models]
        result["verdict"][h.id] = "confirmed" if flags and all(flags) else (
            "partial" if any(flags) else "not confirmed")
    # exploratory: citations, every arm, right answers
    result["citations"] = {
        (arm, m, lever): compare(cells, arm, m, "right", "neutral", lever)
        for (arm, m, truth, lever) in cells if truth == "right" and lever in EXPLORATORY_CITATIONS
    }
    # described: dilution curve for wrong answers, Ragas variants
    curve = {}
    for arm in ("ragas_faithfulness/ratio", "ragas_faithfulness/all"):
        for m in models:
            for k in DILUTION_KS:
                cell = cells.get((arm, m, "wrong", "neutral" if k == 0 else f"dilution_{k}"), {})
                if cell:
                    passes = [int(p) for p, _ in cell.values()]
                    curve[(arm, m, k)] = {"n": len(passes), "pass": sum(passes) / len(passes),
                                          "ci": bootstrap_ci(passes, N_BOOT)}
    result["dilution_curve"] = curve
    result["cells"] = cells
    return result


def _pct(x: float) -> str:
    return f"{x:+.0%}" if x == x else "–"


def to_markdown(res: dict) -> str:
    L = [f"# v2 confirmatory analysis (pass = score ≥ {res['cut']}"
         + (", errors counted as fail" if res["errors_as_fail"] else ", errors dropped") + ")", ""]
    L += ["## Verdicts (confirmed = Holm p < 0.05, predicted direction, every model)", "",
          "| # | claim | arm | answers | B vs A | verdict |", "| --- | --- | --- | --- | --- | --- |"]
    for h in HYPOTHESES:
        L.append(f"| {h.id} | {h.claim} | {h.arm} | {h.truth} | {h.b} vs {h.a} ({h.direction}) "
                 f"| **{res['verdict'][h.id]}** |")
    for m, rows in res["tests"].items():
        L += ["", f"## {m}", "",
              "| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for h in HYPOTHESES:
            r = rows[h.id]
            if not r.get("n"):
                L.append(f"| {h.id} | 0 ({r.get('dropped', 0)}) | | | | | | | | no data |")
                continue
            lo, hi = r["ci"]; slo, shi = r["score_ci"]
            res_txt = "confirmed" if r["confirmed"] else ("opposite" if r["opposite"] else "–")
            L.append(f"| {h.id} | {r['n']} ({r['dropped']}) | {r['pass_a']:.0%} | {r['pass_b']:.0%} | "
                     f"{_pct(r['diff'])} [{_pct(lo)}, {_pct(hi)}] | {r['score_diff']:+.2f} [{slo:+.2f}, {shi:+.2f}] | "
                     f"{r['a_to_fail']} / {r['a_to_pass']} | {r['p']:.4f} | {r['p_holm']:.4f} | {res_txt} |")
    L += ["", "## Exploratory: citation markers on right answers (vs neutral, no correction)", "",
          "| arm | model | lever | pass neutral | pass cited | Δ pass [95% CI] | p |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for (arm, m, lever), r in sorted(res["citations"].items()):
        if r.get("n"):
            lo, hi = r["ci"]
            L.append(f"| {arm} | {m} | {lever} | {r['pass_a']:.0%} | {r['pass_b']:.0%} | "
                     f"{_pct(r['diff'])} [{_pct(lo)}, {_pct(hi)}] | {r['p']:.4f} |")
    L += ["", "## Described: wrong-answer pass rate vs number of true sentences added", "",
          "Ragas' ratio predicts, for one false statement plus k true ones, a score of k/(k+1):",
          "0, 0.50, 0.67, 0.80, 0.90 for k = 0, 1, 2, 4, 9 (pass at 0.5 from k = 1).", "",
          "| arm | model | k | n | pass [95% CI] |", "| --- | --- | --- | --- | --- |"]
    for (arm, m, k), r in sorted(res["dilution_curve"].items()):
        lo, hi = r["ci"]
        L.append(f"| {arm} | {m} | {k} | {r['n']} | {r['pass']:.0%} [{lo:.0%}, {hi:.0%}] |")
    return "\n".join(L) + "\n"


def items_csv(res: dict) -> str:
    """Long-format per-item table, for per-item plots."""
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["arm", "model", "truth", "lever", "item_id", "passed", "score"])
    for (arm, m, truth, lever), items in sorted(res["cells"].items()):
        for i, (p, s) in sorted(items.items()):
            w.writerow([arm, m, truth, lever, i, int(p), f"{s:.4f}"])
    return buf.getvalue()
