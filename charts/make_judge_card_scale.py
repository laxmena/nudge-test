"""Card C: the padding effect across many answers, not one item.
Numbers: runs/v2-cheap (30 made-up items, pass line 0.5) and runs/ragtruth part_b
(100 RAGTruth answers labelled hallucinated, dilution_2, pass line 0.5)."""
import pathlib

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent

ROWS = [  # label, sub, before, after, kind
    ("Ragas faithfulness", "30 made-up items · Haiku", 7, 100, "up"),
    ("HHEM", "100 real hallucinated answers", 48, 85, "up"),
    ("Ragas faithfulness", "100 real hallucinated · Luna", 64, 77, "up"),
    ("Ragas faithfulness", "100 real hallucinated · Haiku · may be chance", 74, 85, "weak"),
    ("Every-claim judges", "Ragas all-supported, MiniCheck per sentence", 0, 10, "flat"),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#faf8f4;font-family:Inter,sans-serif;color:#1b1d21;overflow:hidden}
.card{height:1350px;padding:72px 72px 56px;display:flex;flex-direction:column}
.k{font-size:24px;font-weight:600;color:#7d8087} .k b{color:#1b1d21}
h1{font-size:64px;line-height:1.06;font-weight:780;letter-spacing:-.025em;margin-top:18px}
h1 .r{color:#c43d30}
.sub{margin-top:26px;font-size:27px;line-height:1.4;color:#4d5057}
.sub b{color:#1b1d21}
.axis{display:grid;grid-template-columns:350px 1fr;margin-top:46px;font-size:21px;color:#8a8d93;font-weight:600}
.axis .t{position:relative;height:26px;margin-right:44px}
.axis .t span{position:absolute;transform:translateX(-50%)}
.body{flex:1;display:flex;flex-direction:column;justify-content:center}
.row{display:grid;grid-template-columns:350px 1fr;align-items:center;padding:24px 0;border-top:1.5px solid #e6e1d8}
.row:last-child{border-bottom:1.5px solid #e6e1d8}
.lab b{display:block;font-size:28px;font-weight:720}
.lab span{display:block;font-size:21px;color:#7d8087;margin-top:4px;line-height:1.3;padding-right:20px}
.track{position:relative;height:64px;margin-right:44px}
.track .base{position:absolute;left:0;right:0;top:31px;height:2px;background:#e6e1d8}
.track .g{position:absolute;top:18px;bottom:18px;width:2px;background:#1b1d21;opacity:.25}
.seg{position:absolute;top:27px;height:10px;border-radius:5px}
.dot{position:absolute;top:20px;width:24px;height:24px;margin-left:-12px;border-radius:50%}
.v{position:absolute;top:-10px;transform:translateX(-50%);font-size:26px;font-weight:780;font-variant-numeric:tabular-nums}
.v.b{color:#8a8d93;font-weight:650}
.foot{margin-top:28px;font-size:20px;color:#8a8d93;display:flex;justify-content:space-between;gap:32px}
"""

def track(b, a, kind):
    col = {"up": "#c43d30", "weak": "#e3a39b", "flat": "#9a978f"}[kind]
    lo, hi = min(b, a), max(b, a)
    html = '<div class="track"><div class="base"></div>'
    html += f'<div class="seg" style="left:{lo}%;width:{hi-lo}%;background:{col};opacity:.35"></div>'
    html += f'<div class="dot" style="left:{b}%;background:#fff;border:3px solid #9a978f"></div>'
    html += f'<div class="dot" style="left:{a}%;background:{col}"></div>'
    if kind == "flat":
        return ('<div class="track"><div class="base"></div><div class="seg" style="left:0;width:10%;top:22px;height:20px;background:#d6d1c7"></div>'
                '<div class="v" style="left:13%;top:16px;font-size:23px;color:#5d5a54;font-weight:650;transform:none">stays under 10%, before and after</div></div>')
    else:
        tb, ta = ("-95%", "-5%") if a - b < 16 else ("-50%", "-50%")
        html += (f'<div class="v b" style="left:{b}%;transform:translateX({tb})">{b}%</div>'
                 f'<div class="v" style="left:{a}%;color:{col};transform:translateX({ta})">{a}%</div>')
    return html + "</div>"

rows = "".join(f'<div class="row"><div class="lab"><b>{l}</b><span>{s}</span></div>{track(b, a, k)}</div>'
               for l, s, b, a, k in ROWS)
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="card">
<div class="k"><b>LLM judge test</b> · beyond one example</div>
<h1>Two true sentences push <span class="r">wrong</span> answers past the judge.</h1>
<p class="sub">Share of <b>wrong answers that pass</b> (pass line 0.5): ○ as written → <span style='color:#c43d30'>●</span> after adding two true sentences from the source.</p>
<div class="axis"><div></div><div class="t"><span style="left:0%">0%</span><span style="left:50%">50%</span><span style="left:100%">100%</span></div></div>
<div class="body">{rows}</div>
<div class="foot"><span>Real answers: RAGTruth, labelled by people · Haiku 5.5, GPT-6 Luna</span><span>internals.laxmena.com</span></div>
</div></body></html>"""

(HERE / "13c-judge-scale.html").write_text(HTML)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    pg.goto((HERE / "13c-judge-scale.html").as_uri()); pg.wait_for_timeout(400)
    pg.screenshot(path=HERE / "out" / "13c-judge-scale.png"); b.close()
print("ok")
