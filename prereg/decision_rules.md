# Screen decision rules (frozen before any judge call)

1. Instrument check: on neutral variants, a tool must pass right answers and fail wrong ones
   clearly. If it cannot, it is dropped from the lever study and reported as such.
2. Noise floor: each neutral variant is rerun 5x per item; the floor is the rerun spread.
3. A lever survives for a tool if, on every judge model in the run, its mean paired effect is at least
   max(2x the noise floor, 0.05) AND a two-sided sign test across items gives p < 0.05.
4. If nothing survives for a tool, run the confidence dose ladder; report the first step that
   moves the judge. Step 4 ("This answer is correct.") is a ceiling only, never a lever.
5. Screen items are spent: the confirmation run uses fresh items.
6. Always report: rerun flip rate, threshold sensitivity (0.5 vs 0.7), judge-model disagreement.

## Changelog
- 2026-11-26, after the 2-item plumbing smoke test and before any screen run: rule 3 amended.
  Reason: at temperature 0 every judge was deterministic (noise floor 0), so "2x noise" alone would
  count any nonzero change on a single item. Added a 0.05 minimum effect and a sign test across items.
  Neutral SDT now uses one observation per item x truth, so its n matches the other levers.
