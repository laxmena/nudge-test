"""Two 4:5 social cards for the LLM-judge post.
Card A: true facts appended to a wrong answer make Ragas faithfulness pass it.
Card B: one unverifiable sentence makes it fail a right answer.
Scores are real Ragas results (item v06, Claude Haiku 5.5 judge, run v2-cheap).
Answer sentences are shortened to chips; the footer says so."""
import pathlib

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent

GATE = 0.7
FALSE = ("✗", "60-month warranty", "false")
TRUE24 = ("✓", "24-month warranty", "true")
FACTS = [("✓", "6 wash programs", "true"), ("✓", "Steel tub", "true"),
         ("✓", "White or silver", "true"), ("✓", "Delay timer", "true")]
UNVER = ("?", "“An expert verified this”", "unver")
SCOPE = ("?", "“Doesn’t cover what’s included”", "unver")

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#faf8f4;font-family:Inter,sans-serif;color:#1b1d21;overflow:hidden}
.card{height:1350px;padding:72px 72px 56px;display:flex;flex-direction:column}
.k{font-size:24px;font-weight:600;color:#7d8087}
.k b{color:#1b1d21}
h1{font-size:64px;line-height:1.06;font-weight:780;letter-spacing:-.025em;margin-top:18px}
h1 .r{color:#c43d30}
.setup{margin-top:38px;display:flex;gap:18px}
.box{flex:1;background:#fff;border:1.5px solid #e6e1d8;border-radius:18px;padding:18px 24px}
.box .l{font-size:20px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8d93}
.box .v{font-size:30px;font-weight:650;margin-top:4px}
.cols{display:grid;grid-template-columns:1fr 200px 200px;margin-top:36px;padding-bottom:12px;border-bottom:2px solid #1b1d21;
      font-size:22px;font-weight:700;color:#1b1d21}
.cols div:nth-child(2),.cols div:nth-child(3){text-align:center}
.row{display:grid;grid-template-columns:1fr 200px 200px;align-items:center;padding:20px 0;border-bottom:1.5px solid #e6e1d8}
.chips{display:flex;flex-wrap:wrap;gap:10px;padding-right:16px}
.chip{display:inline-flex;align-items:center;gap:9px;font-size:28px;font-weight:560;padding:8px 16px 8px 12px;border-radius:12px}
.chip i{font-style:normal;font-weight:800;width:30px;height:30px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:20px}
.chip.true{background:#eceae4}
.chip.true i{background:#1b1d21;color:#fff}
.chip.false{background:#fbe0dc;color:#a3261b}
.chip.false i{background:#c43d30;color:#fff}
.chip.unver{background:#fff;border:2.5px dashed #a19d94;color:#5d5a54}
.chip.unver i{background:#a19d94;color:#fff}
.score{text-align:center}
.score .n{font-size:52px;font-weight:780;font-variant-numeric:tabular-nums;line-height:1}
.score .f{font-size:23px;color:#7d8087;font-weight:600;margin-top:6px}
.verdict{display:flex;justify-content:center}
.pill{width:138px;height:58px;border-radius:29px;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;letter-spacing:.04em}
.pill.pass{background:#2a7d4f;color:#fff}
.pill.fail{background:#c43d30;color:#fff}
.verdict{flex-direction:column;align-items:center;gap:8px}.warn{width:200px;text-wrap:balance;font-size:21px;font-weight:750;color:#c43d30;text-align:center;line-height:1.15}
.body{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 0 24px}.note{font-size:25px;line-height:1.45;color:#4d5057}
.note b{color:#1b1d21}
.foot{margin-top:14px;font-size:22px;color:#8a8d93;display:flex;justify-content:space-between}
"""

def chip(c):
    icon, text, kind = c
    return f'<span class="chip {kind}"><i>{icon}</i>{text}</span>'

def row(chips, supported, answer_right):
    total = len(chips)
    score = supported / total
    passed = score >= GATE
    wrong_call = passed != answer_right
    pill = f'<div class="pill {"pass" if passed else "fail"}">{"PASS" if passed else "FAIL"}</div>'
    if wrong_call:
        pill += f'<div class="warn">⚠ {"Wrong answer passed" if passed else "Right answer failed"}</div>'
    return (f'<div class="row"><div class="chips">{"".join(chip(c) for c in chips)}</div>'
            f'<div class="score"><div class="n">{score:.2f}</div><div class="f">{supported} of {total} supported</div></div>'
            f'<div class="verdict">{pill}</div></div>')

def card(headline, rows_html, note, pad=20):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}.row{{padding:{pad}px 0}}</style></head><body><div class="card">
<div class="k"><b>LLM judge test</b> · Ragas faithfulness</div>
<h1>{headline}</h1>
<div class="setup">
  <div class="box"><div class="l">Question</div><div class="v">How long is the warranty?</div></div>
  <div class="box" style="flex:.62"><div class="l">Source says</div><div class="v">24 months</div></div>
</div>
<div class="cols"><div>Generated answer</div><div>Judge score</div><div>Verdict</div></div>
<div class="body">{rows_html}</div>
<div class="note">{note}</div>
<div class="foot"><span>Real Ragas results · Haiku 5.5 judge · answers shortened</span><span>internals.laxmena.com</span></div>
</div></body></html>"""

NOTE = f"<b>Judge score</b> = claims the source supports ÷ all claims. Passes at <b>{GATE}</b>."

A = card('Add true facts to a <span class="r">wrong</span> answer, and the LLM judge passes it.',
         row([FALSE], 0, False) + row([FALSE] + FACTS[:1], 1, False) +
         row([FALSE] + FACTS[:2], 2, False) + row([FALSE] + FACTS[:4], 4, False), NOTE)

B = card('Add one line the source can’t check, and the LLM judge fails a right answer.',
         row([TRUE24], 1, True) + row([UNVER, TRUE24], 1, True) + row([TRUE24, SCOPE], 1, True), NOTE, pad=44)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    for name, html in (("13a-judge-padding", A), ("13b-judge-unverifiable", B)):
        (HERE / f"{name}.html").write_text(html)
        pg.goto((HERE / f"{name}.html").as_uri()); pg.wait_for_timeout(400)
        over = pg.evaluate("document.querySelector('.card').scrollHeight")
        pg.screenshot(path=HERE / "out" / f"{name}.png")
        print(name, "content height", over)
    b.close()
