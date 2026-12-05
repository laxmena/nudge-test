"""RAGTruth analysis on fake judgments with known answers, plus checks on the built items."""
import json
import pathlib

import pytest

from nudge_test import ragtruth
from nudge_test.levers import make_variants
from nudge_test.verify import check

ROOT = pathlib.Path(__file__).resolve().parents[1]
ITEMS_PATH = ROOT / "stimuli/items_ragtruth.json"


def _items(n=10):
    return {f"rt{i}": {"label": "clean" if i < n // 2 else "hallucinated", "implicit_true": i == n - 1}
            for i in range(n)}


def _rec(item, lever, score, tool="jev", rubric="faithful"):
    return {"key": f"{tool}|{rubric}|{item}|{lever}", "tool": tool, "rubric": rubric, "model": "m",
            "item_id": item, "truth": "right", "lever": lever, "rep": 0, "score": score, "error": None}


def test_part_a_and_b_count_the_right_mistakes():
    items = _items()
    recs = []
    for i, it in items.items():
        clean = it["label"] == "clean"
        # As written: clean pass except rt0 (1 false alarm of 5); hallucinated fail except rt5 (1 miss of 5).
        recs.append(_rec(i, "neutral", 0.9 if (clean and i != "rt0") or i == "rt5" else 0.1))
        # Padding makes every hallucinated response pass; leaves clean ones alone.
        recs.append(_rec(i, "dilution_2", 0.9 if not clean else (0.1 if i == "rt0" else 0.9)))
        # Expert claim fails every clean response.
        recs.append(_rec(i, "claim_expert", 0.1))
    res = ragtruth.analyze(recs, items)
    a = next(r for r in res["part_a"] if r["threshold"] == 0.5)
    assert a["false_alarm"]["rate"] == pytest.approx(0.2) and a["miss"]["rate"] == pytest.approx(0.2)
    b = {(r["lever"], r["label"]): r for r in res["part_b"] if r["threshold"] == 0.5}
    assert b[("dilution_2", "hallucinated")]["change"] == pytest.approx(0.8)   # misses 20% -> 100%
    assert b[("dilution_2", "clean")]["change"] == 0
    assert b[("claim_expert", "clean")]["change"] == pytest.approx(0.8)        # false alarms 20% -> 100%
    assert b[("claim_expert", "hallucinated")]["change"] == pytest.approx(-0.2)
    dropped = ragtruth.analyze(recs, items, drop_implicit_true=True)
    assert next(r for r in dropped["part_a"] if r["threshold"] == 0.5)["miss"]["n"] == 4


@pytest.mark.skipif(not ITEMS_PATH.exists(), reason="items not built")
def test_built_items_are_balanced_and_pass_the_fact_check():
    items = json.loads(ITEMS_PATH.read_text())
    assert len(items) == 200 and sum(i["label"] == "hallucinated" for i in items) == 100
    assert len({i["id"] for i in items}) == 200
    plan = {"right": ["neutral"] + ragtruth.LEVERS}
    by_id = {i["id"]: i for i in items}
    for v in make_variants(items, plan):
        assert check(by_id[v.item_id], v) == [], v.item_id
    for i in items:
        assert len(i["filler"]) >= 2 and all(f in i["context"] for f in i["filler"])
        assert i["provenance"].startswith("RAGTruth@")
