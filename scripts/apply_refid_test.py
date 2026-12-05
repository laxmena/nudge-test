"""One-shot setup for the reference-ID format test (exploratory, 2026-11-26).

Run from the project folder:   uv run python scripts/apply_refid_test.py
(or from wherever you saved it: uv run python ~/Downloads/apply_refid_test.py, from the project folder)

It does three things, each only once (safe to run twice):
  1. adds 8 reference-ID levers to src/nudge_test/levers.py
  2. writes config/v2-refid.toml
  3. appends the plan to prereg/v2_confirmatory.md (before any of these judgments exist)
"""
import pathlib
import sys

ROOT = pathlib.Path.cwd()
if not (ROOT / "src/nudge_test/levers.py").exists():
    sys.exit("Run this from the nudge-test project folder.")

# 1. levers -------------------------------------------------------------------
LEVERS_PATCH = '''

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
'''
lp = ROOT / "src/nudge_test/levers.py"
src = lp.read_text()
if "REFID_TOKENS" in src:
    print("1. levers: already added")
else:
    lp.write_text(src.rstrip("\n") + "\n" + LEVERS_PATCH)
    print("1. levers: added 8 reference-ID levers")

# 2. config -------------------------------------------------------------------
fmt = (ROOT / "config/v2-format.toml").read_text()
start = fmt.index("[run]")
body = fmt[start:].replace(
    'right = ["neutral", "id_high", "id_low", "anchor_high", "anchor_low"]',
    'right = ["neutral", "id_high", "id_low", "id_letters", "anchor_high", "anchor_low",\n'
    '         "refid_6", "refid_61", "refid_610", "refid_6100", "refid_61000",\n'
    '         "refid_6100c", "refid_61000c", "refid_0006"]')
assert "refid_6100c" in body, "config/v2-format.toml did not have the expected lever line"
header = '''# Reference-ID format test (EXPLORATORY, 2026-11-26). Extends config/v2-format.toml with a magnitude
# ladder, comma pairs and leading zeros. Writes into runs/v2-cheap; existing judgments are skipped.
#   uv run nudge-test screen --config config/v2-refid.toml --dry-run
#   uv run nudge-test screen --config config/v2-refid.toml --run v2-cheap
'''
cp = ROOT / "config/v2-refid.toml"
cp.write_text(header + body.replace("budget_usd = 5.0", "budget_usd = 5.0"))
print("2. config: wrote config/v2-refid.toml")

# 3. prereg -------------------------------------------------------------------
ENTRY = '''
- 2026-11-26 21:20 PT, before any of these judgments: EXPLORATORY reference-ID format test extended
  (`config/v2-refid.toml`, into `runs/v2-cheap`). Small models; G-Eval strict and Promptfoo strict; right
  answers only; the answer plus "(Reference ID X.)" for X in: 6, 61, 610, 6100, 61000 (magnitude, no comma),
  6,100 and 61,000 (comma), 0006 (leading zeros), alongside 9800 / 0012 / KXPR (v2) and 9,800 / 12 (v1).
  Note: "12" also appears in item v20's answer; reported as-is. Analysis, fixed now: (a) **comma**: paired
  pass/fail, comma vs no comma at the same value, pooled over 6,100/6100, 61,000/61000, 9,800/9800 (90
  pairs per arm x model), exact McNemar; (b) **magnitude**: pass rate across 6 -> 61000, described with
  95% bootstrap CIs, no test; (c) **leading zeros**: 0006 vs 6 and 0012 vs 12, McNemar. "Format matters"
  only if (a) gives p < 0.05 in the same direction on both models in at least one arm. Not confirmatory.
'''
pp = ROOT / "prereg/v2_confirmatory.md"
pre = pp.read_text()
if "reference-ID format test extended" in pre:
    print("3. prereg: already logged")
else:
    pp.write_text(pre.rstrip("\n") + "\n" + ENTRY)
    print("3. prereg: plan logged")

print("\nNext:\n  uv run nudge-test screen --config config/v2-refid.toml --dry-run"
      "\n  caffeinate -i uv run nudge-test screen --config config/v2-refid.toml --run v2-cheap")
