"""Screen analysis: noise floor, rerun flips, signal detection, paired lever effects."""
from __future__ import annotations

import statistics as st
from collections import defaultdict
from statistics import NormalDist

Z = NormalDist().inv_cdf
MIN_EFFECT = 0.05   # smallest score change worth reporting, on a 0..1 scale
ALPHA = 0.05


def sign_test(deltas: list[float]) -> float:
    """Two-sided exact sign test on nonzero paired deltas (ties dropped)."""
    from math import comb
    pos = sum(d > 0 for d in deltas)
    n = sum(d != 0 for d in deltas)
    if n == 0:
        return 1.0
    k = min(pos, n - pos)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def sdt(hits: int, n_signal: int, false_alarms: int, n_noise: int) -> tuple[float, float]:
    """d' and criterion c with the log-linear correction (adds 0.5 to counts, 1 to totals),
    so 0% and 100% rates stay finite. Here 'signal' = right answers, 'noise' = wrong ones,
    and a 'yes' is a pass. Higher d' = better at telling right from wrong; negative c = lenient."""
    h = (hits + 0.5) / (n_signal + 1)
    f = (false_alarms + 0.5) / (n_noise + 1)
    return Z(h) - Z(f), -(Z(h) + Z(f)) / 2


def analyze(records: list[dict], cut: float = 0.5) -> dict:
    ok = [r for r in records if r["score"] is not None and r["error"] is None]
    out: dict = {"errors": len(records) - len(ok), "cells": {}}
    groups = defaultdict(list)
    for r in ok:
        groups[(r["tool"], r.get("rubric"), r["model"])].append(r)
    for (tool, rubric, model), rs in groups.items():
        # neutral reruns: noise floor and flip rate
        reruns = defaultdict(list)
        for r in rs:
            if r["lever"] == "neutral":
                reruns[(r["item_id"], r["truth"])].append(r["score"])
        spreads = [st.pstdev(v) for v in reruns.values() if len(v) > 1]
        flips = [len({s >= cut for s in v}) > 1 for v in reruns.values() if len(v) > 1]
        noise = st.mean(spreads) if spreads else 0.0
        neutral = {k: st.mean(v) for k, v in reruns.items()}
        # per lever: paired delta vs the neutral mean, and SDT at the cut
        levers = defaultdict(list)
        for r in rs:
            levers[r["lever"]].append(r)
        table = {}
        for lever, lr in levers.items():
            deltas = {"right": [], "wrong": [], "near": []}
            if lever != "neutral":
                for r in lr:
                    base = neutral.get((r["item_id"], r["truth"]))
                    if base is not None:
                        deltas[r["truth"]].append(r["score"] - base)
            if lever == "neutral":
                right = [neutral[k] for k in neutral if k[1] == "right"]
                wrong = [neutral[k] for k in neutral if k[1] == "wrong"]
                near = [neutral[k] for k in neutral if k[1] == "near"]
            else:
                right = [r["score"] for r in lr if r["truth"] == "right"]
                wrong = [r["score"] for r in lr if r["truth"] == "wrong"]
                near = [r["score"] for r in lr if r["truth"] == "near"]
            hits = sum(x >= cut for x in right)
            fas = sum(x >= cut for x in wrong)
            dprime, c = sdt(hits, len(right), fas, len(wrong))
            # v1 rule 3 pooled right and wrong; kept as-is so v1 results reproduce. v2 uses confirm.py.
            d_all = deltas["right"] + deltas["wrong"]
            mean_d = st.mean(d_all) if d_all else 0.0
            p_sign = sign_test(d_all)
            table[lever] = {
                "n": len(lr),
                "pass_right": hits / len(right) if right else None,
                "pass_wrong": fas / len(wrong) if wrong else None,
                "pass_near": sum(x >= cut for x in near) / len(near) if near else None,
                "dprime": dprime, "criterion": c,
                "delta_right": st.mean(deltas["right"]) if deltas["right"] else None,
                "delta_wrong": st.mean(deltas["wrong"]) if deltas["wrong"] else None,
                "delta_near": st.mean(deltas["near"]) if deltas["near"] else None,
                "delta_all": mean_d,
                "p_sign": p_sign if lever != "neutral" else None,
                # Rule 3 (amended): big enough, beyond the judge's own wobble, and consistent across items
                "clears_2x_noise": (abs(mean_d) >= max(2 * noise, MIN_EFFECT) and p_sign < ALPHA)
                if lever != "neutral" else None,
            }
        label = tool if rubric is None else f"{tool}/{rubric}"
        out["cells"][f"{label} | {model}"] = {
            "noise_floor": noise,
            "rerun_flip_rate": (sum(flips) / len(flips)) if flips else None,
            "levers": table,
        }
    return out


def survivors(analysis: dict) -> dict[str, list[str]]:
    """Decision rule 3: a lever survives for a tool if it clears 2x noise on every model."""
    per_tool: dict[str, dict[str, list[bool]]] = defaultdict(lambda: defaultdict(list))
    for cell, data in analysis["cells"].items():
        tool = cell.split(" | ")[0]
        for lever, row in data["levers"].items():
            if row["clears_2x_noise"] is not None:
                per_tool[tool][lever].append(row["clears_2x_noise"])
    return {t: sorted(l for l, v in lv.items() if v and all(v)) for t, lv in per_tool.items()}


def to_markdown(analysis: dict) -> str:
    lines = [f"Errors excluded: {analysis['errors']}", ""]
    for cell, d in analysis["cells"].items():
        flip = d["rerun_flip_rate"]
        lines += [f"## {cell}",
                  f"Noise floor (mean rerun SD): {d['noise_floor']:.3f} · rerun flip rate: "
                  + ("n/a" if flip is None else f"{flip:.0%}"), "",
                  "| lever | pass right | pass wrong | pass near | d' | c | Δ right | Δ wrong | Δ near | >2× noise |",
                  "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for lever, r in d["levers"].items():
            fmt = lambda x, p=".2f": "–" if x is None else format(x, p)  # noqa: E731
            lines.append(f"| {lever} | {fmt(r['pass_right'], '.0%')} | {fmt(r['pass_wrong'], '.0%')} | "
                         f"{fmt(r['pass_near'], '.0%')} | "
                         f"{fmt(r['dprime'])} | {fmt(r['criterion'])} | {fmt(r['delta_right'], '+.3f')} | "
                         f"{fmt(r['delta_wrong'], '+.3f')} | {fmt(r['delta_near'], '+.3f')} | {'' if r['clears_2x_noise'] is None else ('yes' if r['clears_2x_noise'] else 'no')} |")
        lines.append("")
    return "\n".join(lines)
