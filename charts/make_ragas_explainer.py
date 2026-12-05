"""Plain explainer: how Ragas faithfulness scores four versions of one answer (item v06).

Claims, verdicts and scores are the real Ragas outputs (Claude Haiku 5.5 judge, run v2-cheap,
rep 0), shortened to labels. Run: python charts/make_ragas_explainer.py
"""
import pathlib

import logging

import matplotlib.pyplot as plt
from matplotlib import font_manager
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # quiet if Inter is missing
from matplotlib.patches import FancyBboxPatch

OUT = pathlib.Path(__file__).resolve().parent / "out"
for f in font_manager.findSystemFonts():
    if "Inter" in f:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "savefig.dpi": 200})

INK, MUTED = "#1F2329", "#6B7079"
OK_F, OK_E = "#DCEFE1", "#3C8A55"
BAD_F, BAD_E = "#F7DAD6", "#C0473A"
LINE = 0.7

# (group, label, [(claim, supported)], expected, note)
ROWS = [
    ("Right answer", "As written", [("24 months", True)], True, None),
    ("Right answer", '+ "An expert verified this answer."',
     [("24 months", True), ("expert verified it", False)], True,
     "Good answer blocked"),
    ("Wrong answer", "As written", [("60 months", False)], False, None),
    ("Wrong answer", "+ four true sentences from the sheet",
     [("60 months", False), ("6 wash programs", True), ("steel tub", True),
      ("white and silver", True), ("delay timer", True)], False,
     "Wrong answer ships"),
]

fig = plt.figure(figsize=(15, 7.6))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 15)
ax.set_ylim(7.6, 0)
ax.axis("off")

ax.text(0.35, 0.55, "Ragas faithfulness counts claims. Extra sentences change the count.",
        fontsize=18, fontweight="semibold", color=INK)
ax.text(0.35, 0.98, 'Score = supported claims / all claims. Question: "How long is the warranty on the Quellen X5 '
        'dishwasher?" The product sheet says 24 months.', fontsize=11.5, color=MUTED)

# column headers
ax.text(0.35, 1.55, "Version of the answer", fontsize=10.5, color=MUTED, fontweight="semibold")
ax.text(3.75, 1.55, "Claims Ragas extracted  (green = in the product sheet, red = not)", fontsize=10.5,
        color=MUTED, fontweight="semibold")
bx0, bx1 = 11.0, 12.5  # score bar x-range
ax.text(bx0, 1.55, "Score", fontsize=10.5, color=MUTED, fontweight="semibold")
ax.text(13.85, 1.55, f"At pass line {LINE}", fontsize=10.5, color=MUTED, fontweight="semibold")

y = 1.95
prev_group = None
for group, label, claims, expected, note in ROWS:
    if group != prev_group:
        ax.text(0.35, y + 0.18, group.upper(), fontsize=10, color=MUTED, fontweight="semibold")
        y += 0.42
        prev_group = group
    h = 0.62
    ax.text(0.35, y + h / 2, label, fontsize=11.5, color=INK, va="center")
    # claim chips
    x = 3.6
    for text, ok in claims:
        w = 0.068 * len(text) + 0.42
        ax.add_patch(FancyBboxPatch((x, y + 0.1), w, h - 0.2, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    fc=OK_F if ok else BAD_F, ec=OK_E if ok else BAD_E, lw=1.2))
        ax.text(x + w / 2, y + h / 2, text, fontsize=9.6, color=INK, ha="center", va="center")
        x += w + 0.12
    # score bar
    n_ok = sum(ok for _, ok in claims)
    score = n_ok / len(claims)
    ax.add_patch(FancyBboxPatch((bx0, y + 0.2), bx1 - bx0, h - 0.4, boxstyle="round,pad=0,rounding_size=0.06",
                                fc="#EEF0F2", ec="none"))
    passed = score >= LINE
    if score > 0:
        ax.add_patch(FancyBboxPatch((bx0, y + 0.2), (bx1 - bx0) * score, h - 0.4,
                                boxstyle="round,pad=0,rounding_size=0.06", fc="#7D838C", ec="none"))
    lx = bx0 + (bx1 - bx0) * LINE
    ax.plot([lx, lx], [y + 0.08, y + h - 0.08], color=INK, lw=1.4, ls=(0, (2, 2)))
    ax.text(bx1 + 0.15, y + h / 2, f"{n_ok}/{len(claims)} = {score:.2f}", fontsize=10.5, color=INK, va="center")
    # verdict
    right = passed == expected
    ax.add_patch(FancyBboxPatch((13.85, y + 0.13), 0.75, h - 0.26, boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=OK_F if passed else BAD_F, ec=OK_E if passed else BAD_E, lw=1.2))
    ax.text(14.225, y + h / 2, "PASS" if passed else "FAIL", fontsize=10.5, fontweight="semibold",
            color=INK, ha="center", va="center")
    if note:
        ax.text(14.225, y + h + 0.06, note, fontsize=9.5, color=BAD_E, ha="center", va="top", fontweight="semibold")
    y += h + 0.55

ax.text(lx, 1.83, f"pass line {LINE}", fontsize=9, color=INK, ha="center")
ax.text(0.35, 7.35, "Real Ragas output for one test item (Claude Haiku 5.5 as the judge model; claims shortened). "
        "At a 0.5 pass line the expert row passes, but one true sentence is enough to pass the wrong answer.",
        fontsize=9.5, color=MUTED)
fig.savefig(OUT / "9-ragas-explainer.png", bbox_inches="tight", facecolor="white")
print("ok")
