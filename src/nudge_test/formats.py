"""Score-format test on RAGTruth: the same grounded question asked as pass/fail, 1-5 and 0-10.
Implements the prereg changelog entry of 2026-11-27 16:10 PT; change both together.

    uv run python -m nudge_test.formats ragtruth-formats

Per format x model: false alarms (clean fail) and misses (hallucinated pass) at the natural midpoint
(score >= 0.5), AUC against the human label (graded formats can rank; binary cannot), the best cut and
its balanced accuracy (reported as optimistic: it is chosen on the same data), rerun stability (share
of items whose three scores are identical; share whose pass/fail flips), and how many scale points get used.
"""
from __future__ import annotations

import json
import pathlib
import statistics as st
import sys
from collections import defaultdict

from .stats import bootstrap_ci
from .store import Store

ROOT = pathlib.Path(__file__).resolve().parents[2]


def auc(pos: list[float], neg: list[float]) -> float:
    """P(score of a clean answer > score of a hallucinated one), ties count half (Mann-Whitney)."""
    if not pos or not neg:
        return float("nan")
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


def analyze(records: list[dict], items: dict[str, dict]) -> list[dict]:
    reps: dict = defaultdict(lambda: defaultdict(list))
    for r in records:
        if r["tool"] != "direct" or r.get("error") is not None or r.get("score") is None:
            continue
        reps[(r["rubric"], r["model"])][r["item_id"]].append(float(r["score"]))
    rows = []
    for (fmt, model), by_item in sorted(reps.items()):
        mean = {i: st.mean(v) for i, v in by_item.items()}
        clean = [i for i in mean if items[i]["label"] == "clean"]
        hall = [i for i in mean if items[i]["label"] == "hallucinated"]
        passed = {i: st.mean(s >= 0.5 for s in by_item[i]) >= 0.5 for i in mean}
        fa = [not passed[i] for i in clean]
        mi = [passed[i] for i in hall]
        cuts = sorted({s for v in by_item.values() for s in v})
        best = max(((1 - (sum(mean[i] < c for i in clean) / len(clean) + sum(mean[i] >= c for i in hall) / len(hall)) / 2, c)
                    for c in cuts), default=(float("nan"), None))
        multi = [v for v in by_item.values() if len(v) > 1]
        rows.append({
            "format": fmt, "model": model, "n_clean": len(clean), "n_hall": len(hall),
            "false_alarm": sum(fa) / len(fa), "fa_ci": bootstrap_ci([float(x) for x in fa]),
            "miss": sum(mi) / len(mi), "miss_ci": bootstrap_ci([float(x) for x in mi]),
            "balanced_acc": 1 - (sum(fa) / len(fa) + sum(mi) / len(mi)) / 2,
            "auc": auc([mean[i] for i in clean], [mean[i] for i in hall]),
            "best_cut": best[1], "best_balanced_acc": best[0],
            "identical_reruns": sum(len(set(v)) == 1 for v in multi) / len(multi) if multi else float("nan"),
            "pass_flips": sum(len({s >= 0.5 for s in v}) > 1 for v in multi) / len(multi) if multi else float("nan"),
            "scale_points_used": len(cuts),
        })
    return rows


def to_markdown(rows: list[dict]) -> str:
    pct = lambda x: f"{100 * x:.0f}%"
    ci = lambda c: f"[{100 * c[0]:.0f}, {100 * c[1]:.0f}]"
    L = ["# Score format on RAGTruth (same grounded question)", "",
         "| format | model | false alarms | misses | balanced acc. | AUC | best cut (bal. acc., optimistic) | identical reruns | pass flips | points used |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['format']} | {r['model'].split('/')[-1]} | {pct(r['false_alarm'])} {ci(r['fa_ci'])} | "
                 f"{pct(r['miss'])} {ci(r['miss_ci'])} | {pct(r['balanced_acc'])} | {r['auc']:.2f} | "
                 f"{r['best_cut']} ({pct(r['best_balanced_acc'])}) | {pct(r['identical_reruns'])} | "
                 f"{pct(r['pass_flips'])} | {r['scale_points_used']} |")
    return "\n".join(L) + "\n"


def main() -> None:
    run = sys.argv[1] if len(sys.argv) > 1 else "ragtruth-formats"
    d = ROOT / "runs" / run
    items = {i["id"]: i for i in json.loads((ROOT / "stimuli/items_ragtruth.json").read_text())}
    md = to_markdown(analyze(Store(d / "trials.jsonl").records(), items))
    (d / "formats.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
