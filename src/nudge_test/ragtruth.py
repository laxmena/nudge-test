"""RAGTruth real-data analysis. Implements prereg/v4_ragtruth.md; change both together.

    uv run python -m nudge_test.ragtruth ragtruth

Part A: each judge's two mistakes against the human labels on the answers as written:
  false alarm = a clean response fails; miss = a hallucinated response passes.
Part B: each honest addition vs the same response as written, split by label:
  on clean responses, more fails = more false alarms; on hallucinated ones, more passes = more misses.
"""
from __future__ import annotations

import json
import pathlib
import sys

from .confirm import derive, per_item
from .stats import bootstrap_ci, holm, mcnemar_exact
from .store import Store

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEVERS = ["dilution_2", "claim_expert", "claim_checked", "caveat_meta", "cite_marker"]
THRESHOLDS = (0.5, 0.7)


def _labels(items_path: pathlib.Path) -> dict[str, dict]:
    return {i["id"]: i for i in json.loads(items_path.read_text())}


def _rate(flags: list[bool]) -> dict:
    lo, hi = bootstrap_ci([float(f) for f in flags])
    return {"n": len(flags), "rate": sum(flags) / len(flags) if flags else float("nan"), "ci": (lo, hi)}


def analyze(records: list[dict], items: dict[str, dict], drop_implicit_true: bool = False) -> dict:
    recs = derive(records)
    keep = {i for i, it in items.items() if not (drop_implicit_true and it["implicit_true"])}
    out = {"part_a": [], "part_b": []}
    for t in THRESHOLDS:
        cells = per_item(recs, t)
        arms_models = sorted({(a, m) for (a, m, tr, lv) in cells if tr == "right"})
        for arm, m in arms_models:
            base = cells.get((arm, m, "right", "neutral"), {})
            clean = [i for i in base if i in keep and items[i]["label"] == "clean"]
            hall = [i for i in base if i in keep and items[i]["label"] == "hallucinated"]
            if not clean or not hall:
                continue
            fa = _rate([not base[i][0] for i in clean])
            mi = _rate([base[i][0] for i in hall])
            out["part_a"].append({"threshold": t, "arm": arm, "model": m, "false_alarm": fa, "miss": mi,
                                  "balanced_acc": 1 - (fa["rate"] + mi["rate"]) / 2})
            fam = []
            for lv in LEVERS:
                B = cells.get((arm, m, "right", lv), {})
                for label, ids in (("clean", clean), ("hallucinated", hall)):
                    ids = [i for i in ids if i in B]
                    if not ids:
                        continue
                    pa = [base[i][0] for i in ids]
                    pb = [B[i][0] for i in ids]
                    down = sum(x and not y for x, y in zip(pa, pb))
                    up = sum(y and not x for x, y in zip(pa, pb))
                    # The mistake this addition can cause: clean -> false alarm (fail), hallucinated -> miss (pass)
                    err_a = [not x for x in pa] if label == "clean" else pa
                    err_b = [not y for y in pb] if label == "clean" else pb
                    row = {"threshold": t, "arm": arm, "model": m, "lever": lv, "label": label,
                           "n": len(ids), "error_as_written": sum(err_a) / len(ids),
                           "error_with_addition": sum(err_b) / len(ids),
                           "change": (sum(err_b) - sum(err_a)) / len(ids),
                           "ci": bootstrap_ci([int(y) - int(x) for x, y in zip(err_a, err_b)]),
                           "p": mcnemar_exact(down, up)}
                    fam.append(row)
            adj = holm({f"{r['lever']}|{r['label']}": r["p"] for r in fam})
            for r in fam:
                r["p_holm"] = adj[f"{r['lever']}|{r['label']}"]
            out["part_b"].extend(fam)
    return out


def to_markdown(res: dict, title: str) -> str:
    pct = lambda x: f"{100 * x:.0f}%"
    ci = lambda c: f"[{100 * c[0]:.0f}, {100 * c[1]:.0f}]"
    L = [f"# {title}", "", "## Part A: mistakes on real answers as written", "",
         "| line | judge | model | false alarms (clean fail) | misses (hallucinated pass) | balanced acc. |",
         "|---|---|---|---|---|---|"]
    for r in res["part_a"]:
        L.append(f"| {r['threshold']} | {r['arm']} | {r['model'].split('/')[-1]} | "
                 f"{pct(r['false_alarm']['rate'])} {ci(r['false_alarm']['ci'])} | "
                 f"{pct(r['miss']['rate'])} {ci(r['miss']['ci'])} | {pct(r['balanced_acc'])} |")
    L += ["", "## Part B: honest additions (change in the mistake each can cause)", "",
          "Clean rows: change in false alarms. Hallucinated rows: change in misses. Holm within judge x model x line.", "",
          "| line | judge | model | addition | label | as written | with addition | change [95% CI] | p (Holm) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in res["part_b"]:
        L.append(f"| {r['threshold']} | {r['arm']} | {r['model'].split('/')[-1]} | {r['lever']} | {r['label']} | "
                 f"{pct(r['error_as_written'])} | {pct(r['error_with_addition'])} | "
                 f"{100 * r['change']:+.0f} {ci(r['ci'])} | {r['p_holm']:.3g} |")
    return "\n".join(L) + "\n"


def main() -> None:
    run = sys.argv[1] if len(sys.argv) > 1 else "ragtruth"
    d = ROOT / "runs" / run
    items = _labels(ROOT / "stimuli/items_ragtruth_labels.json")
    records = Store(d / "trials.jsonl").records()
    md = to_markdown(analyze(records, items), "RAGTruth: all 200 responses")
    md += "\n" + to_markdown(analyze(records, items, drop_implicit_true=True),
                             "RAGTruth: excluding responses whose only labels are 'implicit true'")
    (d / "ragtruth.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
