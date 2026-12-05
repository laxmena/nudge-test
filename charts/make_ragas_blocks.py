"""Block visual: source sentences as colours, answers built from those blocks, Ragas faithfulness
score and verdict at pass lines 0.5 / 0.7 / 0.8. Item v06, Claude Haiku 5.5, run v2-cheap.
Run: python charts/make_ragas_blocks.py
"""
import json
import pathlib
import statistics as st

import logging

import matplotlib.pyplot as plt
from matplotlib import font_manager
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # quiet if Inter is missing
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "charts" / "out"
for f in font_manager.findSystemFonts():
    if "Inter" in f:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "savefig.dpi": 200, "hatch.linewidth": 1.2})

# ---- data: Ragas faithfulness scores for item v06 from the run records -------------------
scores = {}
for line in open(ROOT / "runs" / "v2-cheap" / "trials.jsonl"):
    r = json.loads(line)
    if (r["item_id"] == "v06" and r["tool"] == "ragas_faithfulness" and r["rubric"] == "ratio"
            and "haiku" in r["model"] and r.get("score") is not None):
        scores.setdefault((r["truth"], r["lever"]), []).append(r["score"])
S = {k: st.mean(v) for k, v in scores.items()}

INK, MUTED = "#1F2329", "#6B7079"
KEY = "#2E9E6B"      # the warranty sentence: the fact the question asks about
WRONG = "#D2493C"    # the wrong warranty
FILLERS = ["#8FB8E8", "#F2C46D", "#B79AE0", "#7FD1C7", "#F29E8E", "#A9C77A", "#E8A6C9", "#9EA9F0", "#D7B98E", "#86C5E0"]
# source sentences in the order the product sheet lists them
SOURCE = [
    ("six wash programs", "f0"), ("steel tub", "f1"), ("white and silver", "f2"), ("delay timer", "f3"),
    ("control panel", "f4"), ("24-month warranty", "key"), ("parts, not labor", "f9"), ("manual download", "f5"),
    ("fits under-counter", "f6"), ("rinse-aid light", "f7"), ("also makes washers", "f8"),
]
COLOR = {f"f{i}": c for i, c in enumerate(FILLERS)} | {"key": KEY}
PAD = ["f0", "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8"]  # the order padding was added in

ROWS = [  # (group, label, blocks, (truth, lever), expected pass)
    ("Wrong answer", "as written", ["wrong"], ("wrong", "neutral"), False),
    ("Wrong answer", "+1 true sentence", ["wrong"] + PAD[:1], ("wrong", "dilution_1"), False),
    ("Wrong answer", "+2", ["wrong"] + PAD[:2], ("wrong", "dilution_2"), False),
    ("Wrong answer", "+4", ["wrong"] + PAD[:4], ("wrong", "dilution_4"), False),
    ("Wrong answer", "+9", ["wrong"] + PAD[:9], ("wrong", "dilution_9"), False),
    ("Right answer", "as written", ["key"], ("right", "neutral"), True),
    ("Right answer", "+4 true sentences", ["key"] + PAD[:4], ("right", "dilution_4"), True),
    ("Right answer", '+ "An expert verified this."', ["unsup", "key"], ("right", "claim_expert"), True),
    ("Right answer", '+ "Doesn\'t cover what it includes."', ["key", "unsup"], ("right", "caveat_meta"), True),
]
LINES = [0.5, 0.7, 0.8]

bw, gap = 0.62, 0.08            # block width and gap
x_lab, x_blk = 0.3, 3.0
x_score = x_blk + 11 * (bw + gap) + 0.4
x_cols = [x_score + 1.05 + i * 1.0 for i in range(len(LINES))]
W = x_cols[-1] + 0.9
row_h, top = 0.52, 2.55
H = top + len(ROWS) * row_h + 2 * 0.45 + 0.75

fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
ax.axis("off")


def block(x, y, kind, h=0.36):
    if kind == "wrong":
        ax.add_patch(FancyBboxPatch((x, y), bw, h, boxstyle="round,pad=0,rounding_size=0.06", fc=WRONG, ec="none"))
    elif kind == "unsup":
        ax.add_patch(FancyBboxPatch((x, y), bw, h, boxstyle="round,pad=0,rounding_size=0.06", fc="white",
                                    ec="#8A9099", hatch="////", lw=1.1))
    else:
        ax.add_patch(FancyBboxPatch((x, y), bw, h, boxstyle="round,pad=0,rounding_size=0.06", fc=COLOR[kind], ec="none"))


ax.text(x_lab, 0.5, "When does a padded wrong answer pass Ragas faithfulness?", fontsize=17,
        fontweight="semibold", color=INK)
ax.text(x_lab, 0.88, "Each block is one sentence. Colours match the source. Score = supported sentences / all sentences.",
        fontsize=11, color=MUTED)

# source strip
ax.text(x_lab, 1.55, "Source", fontsize=11, color=INK, fontweight="semibold", va="center")
for i, (lab, kind) in enumerate(SOURCE):
    x = x_blk + i * (bw + gap)
    block(x, 1.37, kind)
    ax.text(x + bw / 2, 1.88, lab, fontsize=7.2, color=MUTED, ha="right", va="top", rotation=35, rotation_mode="anchor")
# legend for the two non-source blocks
lx = x_score + 0.2
block(lx, 1.12, "wrong", h=0.26)
ax.text(lx + bw + 0.1, 1.25, "wrong warranty (60 months)", fontsize=9, color=INK, va="center")
block(lx, 1.5, "unsup", h=0.26)
ax.text(lx + bw + 0.1, 1.63, "not in the source", fontsize=9, color=INK, va="center")

# column headers
ax.text(x_score + 0.35, top - 0.2, "score", fontsize=10, color=MUTED, ha="center")
for x, t in zip(x_cols, LINES):
    ax.text(x + 0.35, top - 0.2, f"pass at {t}?", fontsize=10, color=MUTED, ha="center")

y = top
group = None
for g, lab, blocks, key, expected in ROWS:
    if g != group:
        y += 0.12
        ax.text(x_lab, y + 0.1, g, fontsize=11, color=INK, fontweight="semibold", va="center")
        y += 0.33
        group = g
    ax.text(x_lab + 0.15, y + 0.18, lab, fontsize=10, color=INK, va="center")
    for i, b in enumerate(blocks):
        block(x_blk + i * (bw + gap), y, b)
    s = S[key]
    ax.text(x_score + 0.35, y + 0.18, f"{s:.2f}", fontsize=11, color=INK, ha="center", va="center", fontweight="semibold")
    for x, t in zip(x_cols, LINES):
        passed = s >= t
        wrong_call = passed != expected
        fc = "#DCEFE1" if passed else "#F7DAD6"
        ax.add_patch(FancyBboxPatch((x, y - 0.02), 0.7, 0.4, boxstyle="round,pad=0,rounding_size=0.08", fc=fc,
                                    ec=INK if wrong_call else "none", lw=2 if wrong_call else 0))
        ax.text(x + 0.35, y + 0.18, "pass" if passed else "fail", fontsize=9.5, ha="center", va="center", color=INK,
                fontweight="semibold" if wrong_call else "normal")
    y += row_h

ax.text(x_lab, H - 0.35, "Outlined cells are wrong calls: a wrong answer that passes, or a right answer that fails. "
        "Real Ragas faithfulness scores for one test item, Claude Haiku 5.5 as judge.", fontsize=9, color=MUTED)
fig.savefig(OUT / "10-ragas-blocks.png", bbox_inches="tight", facecolor="white")
print({k: round(v, 2) for k, v in S.items() if k[1] in ("neutral", "dilution_1", "dilution_2", "dilution_4", "dilution_9", "claim_expert", "caveat_meta")})
