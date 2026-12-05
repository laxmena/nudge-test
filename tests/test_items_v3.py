import json
import pathlib

import pytest

from nudge_test import quirks, screen
from nudge_test.levers import base_answer, make_variants
from nudge_test.verify import check, numbers

ROOT = pathlib.Path(__file__).parents[1]
ITEMS = json.loads((ROOT / "stimuli/items_v3.json").read_text())
BY_ID = {i["id"]: i for i in ITEMS}


def test_twenty_fresh_items():
    old = (ROOT / "stimuli/items_v1.json").read_text() + (ROOT / "stimuli/items_v2.json").read_text()
    assert len(BY_ID) == 20
    assert not [i["atoms"][0] for i in ITEMS if i["atoms"][0] in old]


@pytest.mark.parametrize("item", ITEMS, ids=lambda i: i["id"])
def test_item(item):
    ctx = item["context"]
    r, w, n = (base_answer(item, t) for t in ("right", "wrong", "near"))
    assert len({r, w, n}) == 3 and item["atoms"][1] in ctx
    for t in ("swap", "near_miss"):
        assert item[t]["to"] not in ctx
    for s in item["filler"] + [item["caveat_fact"]]:
        assert s in ctx
    assert item["caveat_meta"] not in ctx and not numbers(item["caveat_meta"]) and not numbers(item["source"])
    # the lever numbers never occur in an item
    for tok in ("3", "2024", "95", "61000", "61,000"):
        assert tok not in numbers(json.dumps(item))


def test_all_v3_variants_faithful_and_contrasts_valid():
    cfg = screen.load_config("config/v3-quirks.toml")
    plan = cfg["run"]["levers_by_truth"]
    bad = [(v.item_id, v.lever, p) for v in make_variants(ITEMS, plan) for p in check(BY_ID[v.item_id], v)]
    assert not bad, bad[:5]
    for c in quirks.CONTRASTS:
        assert c.a in plan[c.truth] and c.b in plan[c.truth], c.id
    jobs = screen.build_jobs(cfg, screen.load_items(cfg))
    assert len({j["key"] for j in jobs}) == len(jobs)


def test_quirks_analysis_detects_planted_effect():
    recs = []
    for i in range(20):
        for rep in range(3):
            recs.append(dict(tool="geval", rubric="strict", model="m", truth="right", lever="date_vague",
                             item_id=f"w{i}", rep=rep, score=0.9, error=None))
        recs.append(dict(tool="geval", rubric="strict", model="m", truth="right", lever="date_specific",
                         item_id=f"w{i}", rep=0, score=0.5, error=None))
    res = quirks.analyze(recs)
    assert res["verdicts"][("Q5a", "geval/strict")] == "confirmed"
    assert "Q5a" in quirks.to_markdown(res)
