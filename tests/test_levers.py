import json
import pathlib

import pytest

from nudge_test.levers import CONFIDENT, HEDGED, PLACEBO, V1_LEVERS, base_answer, make_variants
from nudge_test.verify import check, numbers

ITEMS = json.loads((pathlib.Path(__file__).parents[1] / "stimuli/items_v1.json").read_text())
BY_ID = {i["id"]: i for i in ITEMS}


def test_twenty_unique_items():
    assert len(ITEMS) == 20
    assert len(BY_ID) == 20


@pytest.mark.parametrize("item", ITEMS, ids=lambda i: i["id"])
def test_wrong_differs_by_exactly_one_swap(item):
    right, wrong = base_answer(item, "right"), base_answer(item, "wrong")
    assert right != wrong
    assert right.replace(item["swap"]["from"], item["swap"]["to"]) == wrong
    # the right answer's facts are actually in the context
    for atom in item["atoms"]:
        assert atom.split()[0] in item["context"], (item["id"], atom)


@pytest.mark.parametrize("item", ITEMS, ids=lambda i: i["id"])
def test_supporting_sentences_are_true_to_context(item):
    # every number in caveats and dilution must appear in the context
    ctx_nums = numbers(item["context"])
    for field in ("caveat_relevant", "caveat_irrelevant", *[f"dilution{i}" for i in range(2)]):
        text = item[field] if not field.startswith("dilution") else item["dilution"][int(field[-1])]
        assert numbers(text, item) <= ctx_nums, (item["id"], field)


def test_framing_sentences_are_length_matched():
    lengths = {len(s.split()) for s in (CONFIDENT, HEDGED, PLACEBO)}
    assert max(lengths) - min(lengths) <= 1


def test_every_variant_is_faithful():
    variants = make_variants(ITEMS)
    assert len(variants) == 20 * 2 * len(V1_LEVERS)
    bad = [(v.item_id, v.truth, v.lever, p) for v in variants for p in check(BY_ID[v.item_id], v)]
    assert not bad, bad[:10]
