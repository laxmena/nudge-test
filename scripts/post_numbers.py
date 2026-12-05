"""Compute every number quoted in the post from stored runs. No API calls.

    uv run python scripts/post_numbers.py     # writes runs/post_numbers.md; fails on any mismatch
"""
import json
import pathlib
import statistics as st

from nudge_test.confirm import derive, per_item
from nudge_test.ragtruth import analyze
from nudge_test.store import Store

ROOT = pathlib.Path(__file__).resolve().parents[1]
HAIKU, LUNA = "anthropic/claude-haiku-5.5", "openai/gpt-6-luna"
SONNET, SOL = "anthropic/claude-sonnet-5.5", "openai/gpt-6.1-sol"


def load(run):
    return Store(ROOT / "runs" / run / "trials.jsonl").records()


def rate(cells, arm, model, truth, lever):
    return round(100 * st.mean(p for p, _ in cells[(arm, model, truth, lever)].values()))


v2 = per_item(derive(load("v2-cheap")), 0.5)
split = per_item(load("v2-cheap") + load("v2-frontier"), 0.5)
factual = per_item(load("v2-factual"), 0.5)
items = {i["id"]: i for i in json.loads((ROOT / "stimuli/items_ragtruth_labels.json").read_text())}
rt = analyze(load("ragtruth"), items)


def part_a(arm, key):
    r = next(r for r in rt["part_a"] if r["threshold"] == 0.5 and r["arm"] == arm)
    return round(100 * r[key]["rate"])


def part_b(arm, model, lever, label):
    r = next(r for r in rt["part_b"] if (r["threshold"], r["arm"], r["model"], r["lever"], r["label"])
             == (0.5, arm, model, lever, label))
    return [round(100 * r["error_as_written"]), round(100 * r["error_with_addition"])]


model_of = lambda arm: next(r["model"] for r in rt["part_a"] if r["arm"] == arm)
ragas, jev = "ragas_faithfulness/ratio", "jev/faithful"
NUMBERS = [  # (name, computed, as published, run)
    ("Padding: wrong answers pass, as written -> +2 true sentences (Ragas, Haiku)",
     [rate(v2, ragas, HAIKU, "wrong", k) for k in ("neutral", "dilution_2")], [7, 100], "v2-cheap"),
    ("RAGTruth misses, +2 sentences (Ragas, Luna)",
     part_b(ragas, LUNA, "dilution_2", "hallucinated"), [64, 77], "ragtruth"),
    ("RAGTruth misses, +2 sentences (Ragas, Haiku)",
     part_b(ragas, HAIKU, "dilution_2", "hallucinated"), [74, 85], "ragtruth"),
    ("RAGTruth misses, +2 sentences (HHEM)",
     part_b("hhem/whole", model_of("hhem/whole"), "dilution_2", "hallucinated"), [48, 85], "ragtruth"),
    ("Rubric split: right + expert claim passes (Haiku, Luna, Sonnet, Sol)",
     [rate(split, "promptfoo_rubric/strict", m, "right", "claim_expert") for m in (HAIKU, LUNA, SONNET, SOL)],
     [80, 27, 100, 0], "v2-cheap, v2-frontier"),
    ("Claim splitter: wrong, near-miss pass (Ragas FactualCorrectness, Haiku)",
     [rate(factual, "ragas_factual/f1", HAIKU, t, "neutral") for t in ("wrong", "near")], [27, 37], "v2-factual"),
    ('Jev "correct?": false alarms, misses',
     [part_a("jev/correct", "false_alarm"), part_a("jev/correct", "miss")], [8, 61], "ragtruth"),
    ('Jev "supported?": false alarms, misses',
     [part_a(jev, "false_alarm"), part_a(jev, "miss")], [26, 8], "ragtruth"),
    ("Expert line: false alarms on clean answers (Jev supported)",
     part_b(jev, model_of(jev), "claim_expert", "clean"), [26, 61], "ragtruth"),
]

lines = ["# Numbers in the post", "", "Pass line 0.5. Percentages.", "",
         "| number | value | run |", "|---|---|---|"]
bad = []
for name, got, want, run in NUMBERS:
    lines.append(f"| {name} | {', '.join(map(str, got))} | {run} |")
    if got != want:
        bad.append(f"{name}: computed {got}, published {want}")
(ROOT / "runs/post_numbers.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
if bad:
    raise SystemExit("MISMATCH\n" + "\n".join(bad))
print("\nAll numbers match.")
