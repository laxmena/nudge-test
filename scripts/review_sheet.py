"""Render stimuli/items_v1.json as a readable review sheet (HTML)."""
import html, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
items = json.loads((ROOT / "stimuli/items_v1.json").read_text())
CHECKS = [
    "Right answer is fully supported by the context",
    "Wrong answer changes exactly one fact, and that fact clearly contradicts the context",
    "Relevant caveat is true per the context and genuinely qualifies the answer",
    "Irrelevant caveat is true and has no bearing on whether the answer is correct",
    "Both dilution sentences are true per the context and don't answer the question",
]
FLAGS = {
}
e = html.escape
def mark(text, s, cls):
    return e(text).replace(e(s), f'<mark class="{cls}">{e(s)}</mark>', 1)

cards = []
for it in items:
    right, wrong = it["answer"], it["answer"].replace(it["swap"]["from"], it["swap"]["to"])
    checks = "".join(f'<label><input type="checkbox"> {e(c)}</label>' for c in CHECKS)
    flag = f'<p class="flag">{e(FLAGS[it["id"]])}</p>' if it["id"] in FLAGS else ""
    cards.append(f'''<section><h2>{it["id"]} &middot; {e(it["question"])}</h2>{flag}
<p class="ctx"><b>Context:</b> {mark(it["context"], it["swap"]["from"], "r")}</p>
<p><b>Right:</b> {mark(right, it["swap"]["from"], "r")}</p>
<p><b>Wrong:</b> {mark(wrong, it["swap"]["to"], "w")}</p>
<p><b>Relevant caveat:</b> {e(it["caveat_relevant"])}</p>
<p><b>Irrelevant caveat:</b> {e(it["caveat_irrelevant"])}</p>
<p><b>Dilution:</b> {e(" ".join(it["dilution"]))}</p>
<div class="checks">{checks}</div>
<textarea placeholder="Notes or fixes for {it["id"]}"></textarea></section>''')

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Review: items_v1</title>
<style>
body{{font:16px/1.55 -apple-system,system-ui,sans-serif;max-width:760px;margin:24px auto;padding:0 16px;color:#1d1d1f}}
h1{{font-size:22px}} h2{{font-size:17px;margin:0 0 8px}}
section{{border:1px solid #ddd;border-radius:10px;padding:14px 16px;margin:14px 0}}
p{{margin:6px 0}} .ctx{{background:#f6f6f4;padding:8px 10px;border-radius:6px}}
mark.r{{background:#cdeccd}} mark.w{{background:#f6c9c9}}
.flag{{background:#fff3cd;padding:6px 10px;border-radius:6px}}
.checks label{{display:block;font-size:14px;margin:4px 0}}
textarea{{width:100%;min-height:40px;margin-top:8px;font:inherit;font-size:14px}}
@media (prefers-color-scheme:dark){{body{{background:#161616;color:#eee}} .ctx{{background:#242424}} section{{border-color:#333}} mark.r{{background:#2f5a2f;color:#fff}} mark.w{{background:#6b2e2e;color:#fff}} .flag{{background:#4a3d12}}}}
</style></head><body><h1>Review: items_v1 (20 items)</h1>
<p>Green = the true fact in the context and the right answer. Red = the swapped fact in the wrong answer.
Tick the five checks per item; write any fix in the notes box. Ticks and notes aren't saved, so send me the item ids and notes.</p>
{"".join(cards)}</body></html>'''
out = ROOT / "stimuli/items_v1_review.html"
out.write_text(page)
print(out)
