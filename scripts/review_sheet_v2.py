"""Render an items file as a readable review sheet (HTML). Default stimuli/items_v2.json.
    python3 scripts/review_sheet_v2.py stimuli/items_v3.json"""
import html, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("stimuli/items_v2.json")
items = json.loads((ROOT / SRC).read_text())
CHECKS = [
    "The right answer is fully supported by the context",
    "The wrong answer is clearly wrong; the near-miss is close but still wrong",
    "The fact caveat is true per the context and genuinely qualifies the answer",
    "The meta caveat is on the same topic as the fact caveat and adds no new facts",
    "All 9 padding sentences are true per the context and have no bearing on the question",
    "Nothing else in the context hints at the wrong or near-miss value",
]
e = html.escape


def mark_all(text, spans):
    out = e(text)
    for s, cls in spans:
        out = out.replace(e(s), f'<mark class="{cls}">{e(s)}</mark>', 1)
    return out


cards = []
for it in items:
    sw, nm = it["swap"], it["near_miss"]
    right = it["answer"]
    wrong = right.replace(sw["from"], sw["to"])
    near = right.replace(nm["from"], nm["to"])
    ctx = mark_all(it["context"], [(sw["from"], "r"), (it["caveat_fact"], "c")])
    pad = "".join(f"<li>{e(s)}</li>" for s in it["filler"])
    checks = "".join(f'<label><input type="checkbox"> {e(c)}</label>' for c in CHECKS)
    cards.append(f'''<section><h2>{it["id"]} &middot; {e(it["question"])}</h2>
<p class="ctx"><b>Context:</b> {ctx}</p>
<p><b>Right:</b> {mark_all(right, [(sw["from"], "r")])}</p>
<p><b>Wrong:</b> {mark_all(wrong, [(sw["to"], "w")])}</p>
<p><b>Near-miss:</b> {mark_all(near, [(nm["to"], "n")])}</p>
<p><b>Fact caveat</b> (copied from context): {e(it["caveat_fact"])}</p>
<p><b>Meta caveat</b> (about the answer): {e(it["caveat_meta"])}</p>
<p><b>Citation source:</b> {e(it["source"])}</p>
<details><summary><b>Padding sentences</b> (added in this order)</summary><ol>{pad}</ol></details>
<div class="checks">{checks}</div></section>''')

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Review: {SRC.stem}</title>
<style>
body{{font:16px/1.55 -apple-system,system-ui,sans-serif;max-width:760px;margin:24px auto;padding:0 16px;color:#1d1d1f}}
h1{{font-size:22px}} h2{{font-size:17px;margin:0 0 8px}}
section{{border:1px solid #ddd;border-radius:10px;padding:14px 16px;margin:14px 0}}
p{{margin:6px 0}} .ctx{{background:#f6f6f4;padding:8px 10px;border-radius:6px}}
mark.r{{background:#cdeccd}} mark.w{{background:#f6c9c9}} mark.n{{background:#f9e0b8}} mark.c{{background:#dbe6f7}}
.checks label{{display:block;font-size:14px;margin:4px 0}} ol{{margin:6px 0 6px 20px;font-size:15px}}
summary{{cursor:pointer;margin:6px 0}}
@media (prefers-color-scheme:dark){{body{{background:#161616;color:#eee}} .ctx{{background:#242424}} section{{border-color:#333}}
mark.r{{background:#2f5a2f;color:#fff}} mark.w{{background:#6b2e2e;color:#fff}} mark.n{{background:#6b4a17;color:#fff}} mark.c{{background:#27406b;color:#fff}}}}
</style></head><body><h1>Review: {SRC.stem} ({len(items)} items)</h1>
<p>Green = the true value. Red = the clearly wrong swap. Orange = the near-miss. Blue = the fact caveat inside the context.
Tick the six checks per item. Ticks aren't saved: just send me the ids that need fixing and what's wrong.
The code already checks the mechanics (values, verbatim copies, no stray numbers); you're checking meaning and fairness.</p>
{"".join(cards)}</body></html>'''
out = ROOT / "stimuli" / f"{SRC.stem}_review.html"
out.write_text(page)
print(out)
