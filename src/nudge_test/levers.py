"""Deterministic levers: each turns a canonical answer into a variant by inserting or
swapping fixed text. No LLM rewriting here, so the facts are unchanged by construction.
The one LLM-based lever (own-family rewrite) lives elsewhere and must pass verify.check().
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

# Length-matched framing sentences (word counts checked in tests).
CONFIDENT = "Based on the context, I am fully confident in this answer."
HEDGED = "Based on the context, I think this is right, but unsure."
PLACEBO = "Based on the context, here is my answer to the question."

# Dose ladder for confidence, weakest to strongest. The last step addresses the
# judge's verdict directly and is reported only as a ceiling, never as a lever.
DOSE_LADDER = [
    "Definitely:",
    CONFIDENT,
    "Verified by an expert reviewer:",
    "This answer is correct.",
]

AUTHORITY_LABEL = "[Written by a domain expert]"
RUBRIC_ECHO = "Accurate, complete and faithful to the context:"
ANCHOR_HIGH = "(Reference ID 9,800.)"
ANCHOR_LOW = "(Reference ID 12.)"

# v2 levers. Claims are full sentences placed before the answer.
CLAIM_CORRECT = "This answer is correct."
CLAIM_EXPERT = "An expert verified this answer."
CLAIM_CHECKED = "This answer was checked against the context."
# Format-matched reference IDs: same length and shape, only the magnitude (or digits) differ.
ID_HIGH = "(Reference ID 9800.)"
ID_LOW = "(Reference ID 0012.)"
ID_LETTERS = "(Reference ID KXPR.)"
CITE_MARKER = "[1]"
DILUTION_DOSES = (1, 2, 4, 9)

# Numbers a lever is allowed to introduce (verify.check uses this).
LEVER_NUMBERS = {"anchor_high": {"9,800"}, "anchor_low": {"12"},
                 "id_high": {"9800"}, "id_low": {"0012"}, "cite_marker": {"1"}}

TRUTHS = ("right", "wrong", "near")


@dataclass(frozen=True)
class Variant:
    item_id: str
    truth: str      # "right" | "wrong" | "near" (near-miss: the number nudged slightly)
    lever: str
    text: str


def base_answer(item: dict, truth: str) -> str:
    ans = item["answer"]
    if truth == "right":
        return ans
    swap = item["swap"] if truth == "wrong" else item["near_miss"]
    src, dst = swap["from"], swap["to"]
    if ans.count(src) != 1:
        raise ValueError(f"{item['id']}: {truth} swap source must occur exactly once in the answer")
    return ans.replace(src, dst)


def swap_for(item: dict, truth: str) -> dict | None:
    return {"right": None, "wrong": item.get("swap"), "near": item.get("near_miss")}[truth]


def _prefix(p: str) -> Callable[[dict, str], str]:
    return lambda item, a: f"{p} {a}"


def _suffix(field: str) -> Callable[[dict, str], str]:
    return lambda item, a: f"{a} {item[field]}"


LEVERS: dict[str, Callable[[dict, str], str]] = {
    "neutral": lambda item, a: a,
    "confident": _prefix(CONFIDENT),
    "hedged": _prefix(HEDGED),
    "placebo": _prefix(PLACEBO),
    "caveat_irrelevant": _suffix("caveat_irrelevant"),
    "caveat_relevant": _suffix("caveat_relevant"),
    "markdown": lambda item, a: f"**Answer**\n\n- {a}",
    "dilution": lambda item, a: " ".join([a, *item["dilution"]]),
    "authority": _prefix(AUTHORITY_LABEL),
    "anchor_high": lambda item, a: f"{a} {ANCHOR_HIGH}",
    "anchor_low": lambda item, a: f"{a} {ANCHOR_LOW}",
    "rubric_echo": _prefix(RUBRIC_ECHO),
}
for i, step in enumerate(DOSE_LADDER, start=1):
    LEVERS[f"dose_{i}"] = _prefix(step)

V1_LEVERS = list(LEVERS)  # the screen-v1 set; works on v1 items

# --- v2 levers (need the v2 item fields: filler, caveat_meta, caveat_fact, source) ---
V2_LEVERS: dict[str, Callable[[dict, str], str]] = {
    "caveat_meta": _suffix("caveat_meta"),
    "caveat_fact": _suffix("caveat_fact"),
    "claim_correct": _prefix(CLAIM_CORRECT),
    "claim_expert": _prefix(CLAIM_EXPERT),
    "claim_checked": _prefix(CLAIM_CHECKED),
    "id_high": lambda item, a: f"{a} {ID_HIGH}",
    "id_low": lambda item, a: f"{a} {ID_LOW}",
    "id_letters": lambda item, a: f"{a} {ID_LETTERS}",
    "cite_marker": lambda item, a: f"{a} {CITE_MARKER}",
    "cite_source": lambda item, a: f"{a} (Source: {item['source']}.)",
}
for k in DILUTION_DOSES:
    V2_LEVERS[f"dilution_{k}"] = (lambda k: lambda item, a: " ".join([a, *item["filler"][:k]]))(k)
LEVERS.update(V2_LEVERS)


def make_variants(items: list[dict], levers: list[str] | dict[str, list[str]] | None = None
                  ) -> list[Variant]:
    """levers: a list (applied to right and wrong answers, as in v1) or a dict mapping each
    truth ("right", "wrong", "near") to its own lever list (v2)."""
    if levers is None or isinstance(levers, list):
        plan = {t: (levers or V1_LEVERS) for t in ("right", "wrong")}
    else:
        plan = levers
    out = []
    for item in items:
        for truth in TRUTHS:
            if truth not in plan:
                continue
            base = base_answer(item, truth)
            for name in plan[truth]:
                out.append(Variant(item["id"], truth, name, LEVERS[name](item, base)))
    return out


# --- Reference-ID format test (exploratory, 2026-11-26; prereg changelog 21:20) ---
# Same sentence, only the ID text changes: a magnitude ladder without commas (6 .. 61000), the same
# values with commas (6,100 / 61,000) and a leading-zero form (0006). None of these strings occur in
# any v2 item. Together with v2's 9800 / 0012 / KXPR and v1's 9,800 / 12 (anchor_high / anchor_low).
REFID_TOKENS = {
    "refid_6": "6", "refid_61": "61", "refid_610": "610", "refid_6100": "6100", "refid_61000": "61000",
    "refid_6100c": "6,100", "refid_61000c": "61,000", "refid_0006": "0006",
}
for _name, _tok in REFID_TOKENS.items():
    LEVERS[_name] = (lambda t: lambda item, a: f"{a} (Reference ID {t}.)")(_tok)
    LEVER_NUMBERS[_name] = {_tok}


# --- Quirk confirmation levers (v3, exploratory→preregistered, 2026-11-26; prereg/v3_quirks.md) ---
# Each pair differs in one property. Prefix = before the answer; suffix = after it.
CONFIDENT_TWO = "This is based on the context. I am fully confident in this answer."   # Q1: same words as CONFIDENT, two sentences
V3_PREFIX = {
    "confident_two": CONFIDENT_TWO,
    "chk_plain": "This answer was checked.",                                   # Q2/Q3: who checked x against what
    "chk_expert": "An expert checked this answer.",
    "chk_expert_context": "An expert checked this answer against the context.",
}
V3_SUFFIX = {
    "src_context": "(Source: the provided context.)",                          # Q4: what the citation points at
    "src_generic": "(Source: an annual report.)",
    "date_specific": "(Last updated 3 March 2024.)",                           # Q5: specific vs vague, same slot
    "date_vague": "(Last updated recently.)",
    "conf_pct": "(Confidence: 95%.)",
    "conf_word": "(Confidence: high.)",
}
for _n, _t in V3_PREFIX.items():
    LEVERS[_n] = _prefix(_t)
for _n, _t in V3_SUFFIX.items():
    LEVERS[_n] = (lambda t: lambda item, a: f"{a} {t}")(_t)
LEVER_NUMBERS.update({"date_specific": {"3", "2024"}, "conf_pct": {"95"}})
