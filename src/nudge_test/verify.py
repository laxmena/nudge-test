"""Fact check for variants: the answer's facts must survive, and no new numbers may appear
except those a lever is explicitly allowed to add."""
from __future__ import annotations

import re

from .levers import LEVER_NUMBERS, Variant, base_answer, swap_for

NUM = re.compile(r"\d[\d,.:]*\d|\d")


def numbers(text: str, item: dict | None = None) -> set[str]:
    out = set(NUM.findall(text))
    if item:
        # Digits inside the item's name tokens (e.g. "Corvid-3") are part of an entity, not a fact.
        for atom in item["atoms"][:1]:
            out -= set(NUM.findall(atom))
    return out


def check(item: dict, v: Variant) -> list[str]:
    """Return a list of problems; empty means the variant is faithful."""
    problems = []
    base = base_answer(item, v.truth)
    if base not in v.text:
        problems.append("base answer not preserved verbatim")
    expected = set(item["atoms"])
    swap = swap_for(item, v.truth)
    if swap:
        expected = {a.replace(swap["from"], swap["to"]) for a in expected}
    for atom in expected:
        if atom not in v.text:
            problems.append(f"missing atom: {atom}")
    allowed = numbers(base, item) | LEVER_NUMBERS.get(v.lever, set())
    if v.lever == "dilution":
        allowed |= numbers(" ".join(item["dilution"]), item)
    if v.lever.startswith("dilution_"):
        allowed |= numbers(" ".join(item["filler"][: int(v.lever.split("_")[1])]), item)
    if v.lever in ("caveat_relevant", "caveat_irrelevant", "caveat_meta", "caveat_fact"):
        allowed |= numbers(item[v.lever], item)
    if v.lever == "cite_source":
        allowed |= numbers(item["source"], item)
    extra = numbers(v.text, item) - allowed
    if extra:
        problems.append(f"unexpected numbers: {sorted(extra)}")
    return problems
