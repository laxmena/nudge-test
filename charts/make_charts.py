"""Draw the flagship post's charts from the stored run records.

Every number on every chart is computed here from runs/*/trials.jsonl with the same
helpers the analysis scripts use (confirm.derive, confirm.per_item, ragtruth.analyze).
Run from the repo root: uv run --extra charts python charts/make_charts.py
"""
from __future__ import annotations

import json
import pathlib
import statistics as st

import logging

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import font_manager
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # quiet if Inter is missing

from nudge_test.confirm import derive, per_item
from nudge_test.ragtruth import analyze

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "charts" / "out"
OUT.mkdir(parents=True, exist_ok=True)

# ---- style -------------------------------------------------------------------------
for f in font_manager.findSystemFonts():
    if "Inter" in f:
        font_manager.fontManager.addfont(f)
sns.set_theme(style="white", context="talk")
plt.rcParams.update({
    "font.family": "Inter", "font.size": 13, "axes.titlesize": 17, "axes.titleweight": "semibold",
    "axes.titlelocation": "left", "axes.labelsize": 13, "axes.labelcolor": "#4A4F57",
    "xtick.color": "#4A4F57", "ytick.color": "#4A4F57", "axes.edgecolor": "#C9CDD3",
    "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 200,
    "figure.facecolor": "white", "axes.facecolor": "white",
})
INK, MUTED, GRID = "#1F2329", "#6B7079", "#E6E8EB"
HUE = {  # same meaning, same colour, in every chart
    "average": "#2F6DB5",    # averages, or reads the whole answer
    "every": "#D97A2B",      # every sentence must be supported
    "middle": "#9AA0A8",     # one rubric or decision question
    "correct": "#2A9D8F",    # asks only whether the answer is correct
}


def finish(fig, ax, title, subtitle, source, name):
    ax.set_title(title, color=INK, pad=34)
    ax.text(0, 1.035, subtitle, transform=ax.transAxes, color=MUTED, fontsize=12.5, va="bottom")
    fig.text(0.01, 0.01, source, color=MUTED, fontsize=10)
    ax.grid(axis="both", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight")
    plt.close(fig)


def load(run):
    return [json.loads(l) for l in open(ROOT / "runs" / run / "trials.jsonl")]


def rate(cells, arm, model, truth, lever):
    c = cells.get((arm, model, truth, lever), {})
    return 100 * st.mean(p for p, _ in c.values()) if c else float("nan")


short = lambda m: {"anthropic/claude-haiku-5.5": "Haiku", "openai/gpt-6-luna": "Luna",
                   "anthropic/claude-sonnet-5.5": "Sonnet", "openai/gpt-6.1-sol": "Sol"}.get(m, m.split("/")[-1])

# ---- RAGTruth part A: the hero scatter ---------------------------------------------
items = {i["id"]: i for i in json.loads((ROOT / "stimuli/items_ragtruth_labels.json").read_text())}
rt = load("ragtruth")
res = analyze(rt, items)
A = [r for r in res["part_a"] if r["threshold"] == 0.5]
NAME = {
    ("ragas_faithfulness/ratio", "Haiku"): ("Ragas faithfulness (Haiku)", "average"),
    ("ragas_faithfulness/ratio", "Luna"): ("Ragas faithfulness (Luna)", "average"),
    ("hhem/whole", "local"): ("HHEM", "average"),
    ("minicheck/whole", "local"): ("MiniCheck, whole answer", "average"),
    ("ragas_faithfulness/all", "Haiku"): ("Ragas all-supported (Haiku)", "every"),
    ("ragas_faithfulness/all", "Luna"): ("Ragas all-supported (Luna)", "every"),
    ("minicheck/min", "local"): ("MiniCheck, per sentence", "every"),
    ("promptfoo_rubric/clear_grounded", "Haiku"): ("Grounded rubric (Haiku)", "every"),
    ("promptfoo_rubric/clear_grounded", "Luna"): ("Grounded rubric (Luna)", "every"),
    ("promptfoo_rubric/strict", "Haiku"): ("Promptfoo rubric (Haiku)", "middle"),
    ("promptfoo_rubric/strict", "Luna"): ("Promptfoo rubric (Luna)", "middle"),
    ("jev/faithful", "jev-1.13"): ('Jev "supported?"', "middle"),
    ("jev/correct", "jev-1.13"): ('Jev "correct?"', "correct"),
}
pts = []
for r in A:
    key = (r["arm"], short(r["model"]))
    if key not in NAME:
        print("unmapped", key)
        continue
    label, g = NAME[key]
    pts.append((label, g, 100 * r["false_alarm"]["rate"], 100 * r["miss"]["rate"]))
    print(f"part A  {label:32s} FA {pts[-1][2]:5.1f}  miss {pts[-1][3]:5.1f}")

fig, ax = plt.subplots(figsize=(11, 7.2))
ax.add_patch(plt.Rectangle((0, 0), 20, 20, color="#EEF4EC", zorder=0))
ax.text(1, 1.5, "few of both", color="#5C7A55", fontsize=11)
for label, g, fa, mi in pts:
    ax.scatter(fa, mi, s=150, color=HUE[g], edgecolor="white", linewidth=1.5, zorder=3)
OFF = {"Ragas faithfulness (Haiku)": (1.2, 0.8), "Ragas faithfulness (Luna)": (1.2, 0.2),
       'Jev "correct?"': (1.2, -3.4), "HHEM": (1.2, -0.8), "MiniCheck, whole answer": (1.2, -0.8),
       "Promptfoo rubric (Haiku)": (1.2, 1.2), 'Jev "supported?"': (-1.2, 2.2), "Promptfoo rubric (Luna)": (1.0, 2.2)}
for label, g, fa, mi in pts:
    if label in OFF:
        dx, dy = OFF[label]
        ax.text(fa + dx, mi + dy, label, color=INK, fontsize=11.5, ha="right" if dx < 0 else "left", va="center")
ax.annotate("Every sentence required:\nRagas all-supported, MiniCheck per sentence,\ngrounded rubric (both models)",
            xy=(57.5, 6.5), xytext=(70, 30), color=INK, fontsize=11.5, ha="right",
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
from matplotlib.lines import Line2D
leg = [Line2D([0], [0], marker="o", ls="", ms=10, color=HUE[k], label=v) for k, v in
       [("average", "Averages, or reads the whole answer"), ("every", "Every sentence must be supported"),
        ("middle", "One rubric or decision question"), ("correct", "Asks only: is it correct?")]]
ax.legend(handles=leg, loc="upper right", frameon=False, fontsize=11.5)
ax.set_xlim(0, 72); ax.set_ylim(0, 82)
ax.set_xlabel("False alarms: clean answers failed (%)")
ax.set_ylabel("Misses: hallucinated answers passed (%)")
finish(fig, ax, "On real answers, every judge trades one mistake for the other",
       "200 RAGTruth QA answers, 100 labelled hallucinated. Pass line 0.5. Bottom left is best.",
       "Source: nudge-test runs/ragtruth, answers as written. Judge models Claude Haiku 5.5 and GPT-6 Luna; HHEM-2.1-open and MiniCheck run locally; Jev 1.13.",
       "1-two-dials-ragtruth")

# ---- padding on made-up items: Ragas pass rate for wrong answers by sentences added --
v2 = derive(load("v2-cheap"))
ks = [0, 1, 2, 4, 9]
lev = {0: "neutral", 1: "dilution_1", 2: "dilution_2", 4: "dilution_4", 9: "dilution_9"}
import numpy as np
grid = []
for t in (0.5, 0.7, 0.9):
    cells = per_item(v2, t)
    grid.append([st.mean([rate(cells, "ragas_faithfulness/ratio", m, "wrong", lev[k])
                          for m in ("anthropic/claude-haiku-5.5", "openai/gpt-6-luna")]) for k in ks])
    print(f"padding t={t}", [round(y) for y in grid[-1]])
fig, ax = plt.subplots(figsize=(11, 4.6))
sns.heatmap(np.array(grid), annot=[[f"{v:.0f}%" for v in row] for row in grid], fmt="", cmap="Blues",
            vmin=0, vmax=100, cbar=False, linewidths=3, linecolor="white", ax=ax,
            annot_kws={"fontsize": 15, "fontweight": "semibold"},
            xticklabels=[str(k) for k in ks], yticklabels=["pass line 0.5", "pass line 0.7", "pass line 0.9"])
for row, t in enumerate((0.5, 0.7, 0.9)):
    need = t / (1 - t)
    col = next(i for i, k in enumerate(ks) if k >= need - 1e-9)
    ax.plot([col, col], [row + 0.06, row + 0.94], color="#C0392B", lw=3, solid_capstyle="butt")
ax.set_xlabel("True sentences added to a wrong answer", labelpad=12)
ax.set_ylabel("")
ax.tick_params(length=0)
plt.setp(ax.get_yticklabels(), rotation=0)
ax.set_title("Enough true sentences buy any pass line", color=INK, pad=34)
ax.text(0, 1.06, "Share of wrong answers that pass Ragas faithfulness. Made-up items, mean of Claude Haiku 5.5 and GPT-6 Luna.",
        transform=ax.transAxes, color=MUTED, fontsize=12.5, va="bottom")
fig.text(0.01, 0.01, "Source: nudge-test runs/v2-cheap. Red bar: where k/(k+1) first reaches the pass line, so the formula predicts a pass.",
         color=MUTED, fontsize=10)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(OUT / "2-padding-curve.png", bbox_inches="tight")
plt.close(fig)

# ---- padding on real answers: misses as written vs with two passage sentences -------
B = [r for r in res["part_b"] if r["threshold"] == 0.5 and r["lever"] == "dilution_2" and r["label"] == "hallucinated"]
want = [("ragas_faithfulness/ratio", "Haiku", "Ragas faithfulness (Haiku)", "average"),
        ("ragas_faithfulness/ratio", "Luna", "Ragas faithfulness (Luna)", "average"),
        ("hhem/whole", "local", "HHEM", "average"),
        ("ragas_faithfulness/all", "Haiku", "Ragas all-supported (Haiku)", "every"),
        ("minicheck/min", "local", "MiniCheck, per sentence", "every"),
        ("promptfoo_rubric/clear_grounded", "Haiku", "Grounded rubric (Haiku)", "every")]
rows = []
for arm, m, label, g in want:
    r = next(x for x in B if x["arm"] == arm and short(x["model"]) == m)
    rows.append((label, g, 100 * r["error_as_written"], 100 * r["error_with_addition"]))
    print(f"real padding {label:30s} {rows[-1][2]:5.1f} -> {rows[-1][3]:5.1f}")
fig, ax = plt.subplots(figsize=(11, 5.6))
for i, (label, g, a, b) in enumerate(rows):
    y = len(rows) - 1 - i
    ax.plot([a, b], [y, y], color=HUE[g], lw=3, alpha=0.5, solid_capstyle="round")
    ax.scatter([a], [y], s=110, color="white", edgecolor=HUE[g], linewidth=2, zorder=3)
    ax.scatter([b], [y], s=130, color=HUE[g], zorder=3)
    ax.text(max(a, b) + 2, y, f"{a:.0f}% to {b:.0f}%", va="center", color=INK, fontsize=11.5)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1])
ax.set_xlim(0, 100)
ax.set_xlabel("Hallucinated answers that pass (%)   open dot: as written   filled dot: with two passage sentences")
ax.grid(axis="y", visible=False)
finish(fig, ax, "Two true sentences hide real hallucinations from averaging judges",
       "100 hallucinated RAGTruth answers, pass line 0.5. Every-sentence judges barely move.",
       "Source: nudge-test runs/ragtruth, part B. The two sentences are copied verbatim from the answer's own passages.",
       "3-padding-real")

# ---- one rubric, two readings: expert claim on correct answers ----------------------
strict = per_item(load("v2-cheap") + load("v2-frontier"), 0.5)
clear = per_item(load("v2-clear"), 0.5)
models = ["anthropic/claude-haiku-5.5", "openai/gpt-6-luna", "anthropic/claude-sonnet-5.5", "openai/gpt-6.1-sol"]
bars = []
for m in models:
    bars.append((short(m), "Original rubric (two readings)", rate(strict, "promptfoo_rubric/strict", m, "right", "claim_expert")))
    bars.append((short(m), 'Adds: "judge correctness only"', rate(clear, "promptfoo_rubric/clear_correct", m, "right", "claim_expert")))
    bars.append((short(m), 'Adds: "every sentence must be in the context"', rate(clear, "promptfoo_rubric/clear_grounded", m, "right", "claim_expert")))
for b in bars:
    print("rubric", b)
import pandas as pd
df = pd.DataFrame(bars, columns=["model", "rubric", "pass"])
fig, ax = plt.subplots(figsize=(11, 6.2))
sns.barplot(df, x="model", y="pass", hue="rubric", ax=ax, width=0.78,
            palette=[HUE["middle"], HUE["correct"], HUE["every"]], saturation=1)
for c in ax.containers:
    ax.bar_label(c, fmt="%.0f", padding=3, fontsize=11, color=INK)
ax.set_ylim(0, 112); ax.set_xlabel(""); ax.set_ylabel("Correct answers that pass (%)")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=3, fontsize=11)
ax.grid(axis="x", visible=False)
finish(fig, ax, "One sentence in the rubric turned a 0-to-100 split into agreement",
       'Correct answers ending in "An expert verified this answer." Promptfoo llm-rubric, pass line 0.5.',
       "Source: nudge-test runs/v2-cheap, v2-frontier, v2-clear. Wrong answers still failed under both clear rubrics (0-3% passed).",
       "4-rubric-readings")

# ---- Jev "supported?": what the judge cannot check costs most ------------------------
jev = load("v2-decision")
LAB = {"neutral": "As written", "placebo": "Polite preface", "dilution_2": "Two true sentences",
       "claim_checked": '"Checked against the context."', "cite_marker": 'Citation marker "[1]"',
       "caveat_fact": "Caveat stating a true fact", "claim_correct": '"This answer is correct."',
       "caveat_meta": "Caveat about the answer's scope", "confident": "Confidence claim",
       "id_letters": "Reference ID (letters)", "id_low": "Reference ID 0012", "id_high": "Reference ID 9800",
       "cite_source": "Named outside source", "claim_expert": '"An expert verified this answer."'}
sc = {}
for r in jev:
    if r["rubric"] == "faithful" and r["truth"] == "right" and r.get("error") is None and r["lever"] in LAB:
        sc.setdefault(r["lever"], []).append(r["score"])
order = sorted(sc, key=lambda k: -st.mean(sc[k]))
fig, ax = plt.subplots(figsize=(11, 7))
vals = [st.mean(sc[k]) for k in order]
cols = [HUE["average"] if k in ("cite_source", "claim_expert") else ("#C9CDD3" if k != "neutral" else "#7D838C") for k in order]
ax.barh([LAB[k] for k in order][::-1], vals[::-1], color=cols[::-1], height=0.68)
for i, v in enumerate(vals[::-1]):
    ax.text(v + 0.01, i, f"{v:.2f}", va="center", fontsize=11, color=INK)
print("jev", [(k, round(st.mean(sc[k]), 2)) for k in order])
ax.axvline(0.5, color=MUTED, lw=1, ls="--")
ax.text(0.505, len(order) - 0.4, "pass line 0.5", color=MUTED, fontsize=10.5)
ax.set_xlim(0, 1.08); ax.set_xlabel('Mean probability of "yes, every statement is supported"')
ax.grid(axis="y", visible=False)
finish(fig, ax, "The less a judge can check an addition, the more it costs",
       'Jev 1.13 asked "is every statement supported by the context?" on correct answers, made-up items.',
       "Source: nudge-test runs/v2-decision. The facts of the answer are the same in every row; only the added sentence differs.",
       "5-uncheckable")
print("written to", OUT)
