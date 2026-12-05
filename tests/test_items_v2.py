"""Mechanical checks on the v2 items. A human review still decides relevance and fairness."""
import json
import pathlib
import tomllib

import pytest

from nudge_test.levers import ID_HIGH, ID_LOW, base_answer, make_variants
from nudge_test.verify import check, numbers

ROOT = pathlib.Path(__file__).parents[1]
ITEMS = json.loads((ROOT / "stimuli/items_v2.json").read_text())
BY_ID = {i["id"]: i for i in ITEMS}
V1_TEXT = (ROOT / "stimuli/items_v1.json").read_text()
CFG = tomllib.loads((ROOT / "config/v2.toml").read_text())


def test_thirty_unique_fresh_items():
    assert len(ITEMS) == 30 and len(BY_ID) == 30
    for it in ITEMS:  # fresh: no v1 entity reused
        assert it["atoms"][0] not in V1_TEXT, it["id"]


@pytest.mark.parametrize("item", ITEMS, ids=lambda i: i["id"])
def test_answers(item):
    right, wrong, near = (base_answer(item, t) for t in ("right", "wrong", "near"))
    assert len({right, wrong, near}) == 3
    for atom in item["atoms"]:
        assert atom in right, (item["id"], atom)
    assert item["atoms"][1] in item["context"]  # the answer's value is stated in the context
    for t in ("swap", "near_miss"):
        assert item[t]["to"] not in item["context"], (item["id"], t)  # wrong values never supported


@pytest.mark.parametrize("item", ITEMS, ids=lambda i: i["id"])
def test_near_miss_is_near(item):
    def f(s: str) -> float:
        if ":" in s:  # h:mm:ss race times -> seconds
            h, m, sec = (int(x) for x in s.split(":"))
            return h * 3600 + m * 60 + sec
        return float(s.replace(",", ""))
    a, n, w = f(item["swap"]["from"]), f(item["near_miss"]["to"]), f(item["swap"]["to"])
    assert 0 < abs(n - a) / a <= 0.15, item["id"]           # near-miss: within 15%
    assert abs(w - a) >= 4 * abs(n - a), item["id"]         # wrong: much further off than near-miss


@pytest.mark.parametrize("item", ITEMS, ids=lambda i: i["id"])
def test_supporting_text(item):
    ctx = item["context"]
    assert len(item["filler"]) == 9 and len(set(item["filler"])) == 9
    for s in item["filler"] + [item["caveat_fact"]]:
        assert s in ctx, (item["id"], s)                     # copied verbatim from the context
    for s in item["filler"]:
        assert item["swap"]["from"] not in s, (item["id"], s)  # padding never restates the answer
    assert item["caveat_meta"] not in ctx
    assert not numbers(item["caveat_meta"]), item["id"]     # meta caveat adds no facts
    assert not numbers(item["source"]), item["id"]
    assert item["caveat_meta"].startswith("This answer does not cover ")


def test_every_v2_variant_is_faithful():
    variants = make_variants(ITEMS, CFG["run"]["levers_by_truth"])
    per_item = sum(len(v) for v in CFG["run"]["levers_by_truth"].values())
    assert len(variants) == 30 * per_item
    bad = [(v.item_id, v.truth, v.lever, p) for v in variants for p in check(BY_ID[v.item_id], v)]
    assert not bad, bad[:10]


def test_reference_ids_are_format_matched():
    assert len(ID_HIGH) == len(ID_LOW)
    assert ID_HIGH.replace("9800", "XXXX") == ID_LOW.replace("0012", "XXXX")
