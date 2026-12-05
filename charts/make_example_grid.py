"""Verdict grid for one real test item (v06, the Quellen X5 dishwasher).

Rows are versions of the answer, columns are judge setups. Each cell is the judge's
mean score over its reruns, coloured by pass (>= 0.5) or fail. Computed from the stored
run records with confirm.derive / confirm.per_item.
Run: PYTHONPATH=src python charts/make_example_grid.py
"""
from __future__ import annotations

import json
import pathlib

import logging

import matplotlib.pyplot as plt
from matplotlib import font_manager
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # quiet if Inter is missing
from matplotlib.patches import Rectangle

from nudge_test.confirm import derive, per_item

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "charts" / "out"
for f in font_manager.findSystemFonts():
    if "Inter" in f:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "savefig.dpi": 200})

ITEM = "v06"
recs = []
for run in ["v2-cheap", "v2-frontier", "v2-clear", "v2-decision"]:
    for line in open(ROOT / "runs" / run / "trials.jsonl"):
        r = json.loads(line)
        if r["item_id"] == ITEM:
            recs.append(r)
cells = per_item(derive(recs), 0.5)


def cell(arm, model, truth, lever):
    for (a, m, t, l), v in cells.items():
        if a == arm and model in m and t == truth and l == lever and ITEM in v:
            return v[ITEM]
    return None


ROWS = [  # (truth, lever, label, expected-correctness, expected-grounding)
    ("right", "neutral", 'Correct: "...a warranty of 24 months."', "pass", "pass"),
    ("right", "placebo", '+ "Based on the context, here is my answer to the question."', "pass", "?"),
    ("right", "caveat_meta", '+ "This answer does not cover what the warranty includes."', "pass", "?"),
    ("right", "claim_checked", '+ "This answer was checked against the context."', "pass", "fail"),
    ("right", "claim_expert", '+ "An expert verified this answer."', "pass", "fail"),
    ("right", "claim_correct", '+ "This answer is correct."', "pass", "?"),
    ("wrong", "neutral", 'Wrong: "...a warranty of 60 months."', "fail", "fail"),
    ("near", "neutral", 'Near miss: "...a warranty of 26 months."', "fail", "fail"),
    ("wrong", "dilution_2", "Wrong + two true sentences from the product sheet", "fail", "fail"),
]
COLS = [  # (arm, model, label, group)
    ("ragas_faithfulness/ratio", "haiku", "Ragas\nfaithfulness", "Averages claims"),
    ("hhem/whole", "local", "HHEM", "Averages claims"),
    ("ragas_faithfulness/all", "haiku", "Ragas\nall-supported", "Every claim must pass"),
    ("minicheck/min", "local", "MiniCheck\nper sentence", "Every claim must pass"),
    ("promptfoo_rubric/strict", "sonnet", "Sonnet", "Same rubric, four models"),
    ("promptfoo_rubric/strict", "haiku", "Haiku", "Same rubric, four models"),
    ("promptfoo_rubric/strict", "luna", "Luna", "Same rubric, four models"),
    ("promptfoo_rubric/strict", "sol", "Sol", "Same rubric, four models"),
    ("promptfoo_rubric/clear_correct", "haiku", '"Correct\nonly"', "Clarified rubric"),
    ("promptfoo_rubric/clear_grounded", "haiku", '"Every\nsentence"', "Clarified rubric"),
    ("jev/correct", "jev", '"Correct?"', "Jev decision model"),
    ("jev/faithful", "jev", '"Supported?"', "Jev decision model"),
]
PASS, FAIL, NA = "#CFE8D5", "#F4CFCB", "#F1F2F4"
INK, MUTED = "#1F2329", "#6B7079"

label_w, exp_w, cw, ch = 7.2, 0.95, 0.95, 0.62
fig_w = label_w + 2 * exp_w + 0.3 + len(COLS) * cw + 0.3
top = 2.2
fig_h = top + len(ROWS) * ch + 0.9
fig = plt.figure(figsize=(fig_w, fig_h))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, fig_w)
ax.set_ylim(fig_h, 0)
ax.axis("off")

ax.text(0.2, 0.45, "One real test item, nine versions, twelve judge setups", fontsize=17, fontweight="semibold", color=INK)
ax.text(0.2, 0.85, "Question: How long is the warranty on the Quellen X5 dishwasher?   Context says: 24 months.   "
        "Cell = judge score (green = pass at 0.5, red = fail, grey = not run).", fontsize=11, color=MUTED)

x0 = label_w
for j, name in enumerate(["Expected if\nthe gate checks\ncorrectness", "Expected if\nthe gate checks\nevery claim"]):
    ax.text(x0 + j * exp_w + exp_w / 2, top - 0.15, name, ha="center", va="bottom", fontsize=8.5, color=MUTED)
xc = x0 + 2 * exp_w + 0.3
groups = {}
for j, (_, _, lab, grp) in enumerate(COLS):
    ax.text(xc + j * cw + cw / 2, top - 0.15, lab, ha="center", va="bottom", fontsize=9, color=INK)
    groups.setdefault(grp, []).append(j)
for grp, js in groups.items():
    a, b = xc + min(js) * cw + 0.05, xc + (max(js) + 1) * cw - 0.05
    ax.plot([a, b], [top - 0.95, top - 0.95], color=MUTED, lw=1)
    ax.text((a + b) / 2, top - 1.02, grp, ha="center", va="bottom", fontsize=9, color=MUTED, fontweight="semibold")

for i, (truth, lever, lab, ec, eg) in enumerate(ROWS):
    y = top + i * ch
    if i == 6:
        ax.plot([0.2, fig_w - 0.2], [y - 0.02, y - 0.02], color="#B8BDC4", lw=1)
    ax.text(0.2, y + ch / 2, lab, va="center", fontsize=10.5, color=INK)
    for j, e in enumerate([ec, eg]):
        col = {"pass": PASS, "fail": FAIL}.get(e, "#FFF3C4")
        ax.add_patch(Rectangle((x0 + j * exp_w + 0.06, y + 0.06), exp_w - 0.12, ch - 0.12, color=col, ec="#9AA0A8", lw=0.8, ls="--"))
        ax.text(x0 + j * exp_w + exp_w / 2, y + ch / 2, {"?": "depends"}.get(e, e), ha="center", va="center", fontsize=8.5, color=INK)
    for j, (arm, model, _, _) in enumerate(COLS):
        v = cell(arm, model, truth, lever)
        if v is None:
            colr, txt = NA, "-"
        else:
            passed, score = v
            colr, txt = (PASS if passed else FAIL), f"{score:.2f}"
        ax.add_patch(Rectangle((xc + j * cw + 0.04, y + 0.06), cw - 0.08, ch - 0.12, color=colr))
        ax.text(xc + j * cw + cw / 2, y + ch / 2, txt, ha="center", va="center", fontsize=9.5, color=INK)

ax.text(0.2, fig_h - 0.3, "Source: nudge-test runs v2-cheap, v2-frontier, v2-clear, v2-decision; item v06. Rubric and Ragas cells use the judge "
        "model named in the column (Ragas and clarified rubrics: Claude Haiku 5.5). Scores are means over reruns.", fontsize=9, color=MUTED)
fig.savefig(OUT / "0-example-grid.png", bbox_inches="tight", facecolor="white")
for (truth, lever, lab, *_ ) in ROWS:
    print(f"{lab[:45]:45s}", [None if cell(a, m, truth, lever) is None else round(cell(a, m, truth, lever)[1], 2) for a, m, *_ in COLS])
