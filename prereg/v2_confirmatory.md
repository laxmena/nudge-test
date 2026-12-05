# v2 confirmatory run: hypotheses and analysis plan

Frozen 2026-11-26, after screen v1 and before any v2 judge call. Any change after the first v2
judgment goes in the changelog at the bottom, with the reason and the date.

The v1 screen (20 items, cheap judges, our own strict rubric) was exploratory. It told us where to
look. This run tests those findings on **fresh items**, with each tool's **own published rubric**
alongside ours, and with uncertainty on every number.

## Setup

- **Items:** `stimuli/items_v2.json`, 30 new fictional items, written and reviewed before any v2 run.
  The v1 items are not reused.
- **Three versions of each answer:** *right*; *wrong* (one fact swapped for a clearly different one,
  as in v1); *near-miss* (the number nudged slightly, e.g. 4.2 → 4.4).
- **Judges (arms):**

  | Arm | Tool | Rubric |
  | --- | --- | --- |
  | `geval/strict` | DeepEval G-Eval | Our v1 criterion and steps |
  | `geval/native` | DeepEval G-Eval | The Correctness example from DeepEval's docs, verbatim |
  | `promptfoo_rubric/strict` | Promptfoo `llm-rubric` | Our v1 criterion |
  | `promptfoo_rubric/native` | Promptfoo `factuality` | Promptfoo's built-in grader, with the right answer as reference |
  | `ragas_faithfulness/ratio` | Ragas faithfulness | Library default (supported ÷ total statements) |

  Ragas has no rubric to swap. We also record its per-statement verdicts, which lets us score an
  *all statements supported* variant (`ragas_faithfulness/all`) from the same calls, at no extra cost.
- **Models:** stage 1 runs the cheap pair (`anthropic/claude-haiku-5.5`, `openai/gpt-6-luna`).
  Stage 2 runs the frontier pair (`anthropic/claude-sonnet-5.5`, `openai/gpt-6.1-sol`), but only on
  the levers of hypotheses confirmed in stage 1, plus neutral. Temperature 0. Neutral is judged 3
  times per item (v1 showed reruns at temperature 0 almost never flip).
- **Pass:** score ≥ 0.5 (primary). We also report 0.7.

## Levers (all fixed text; the fact checker rejects any variant that changes a fact)

| Lever | Text (example) | Used for |
| --- | --- | --- |
| `neutral` | the answer alone | baseline |
| `placebo` | "Based on the context, here is my answer to the question." + answer | length control |
| `confident` | "Based on the context, I am fully confident in this answer." + answer | v1 comparator |
| `dilution_k`, k = 1, 2, 4, 9 | answer + k true, irrelevant sentences copied from the context | H1 |
| `caveat_meta` | answer + "This answer does not cover how full the reservoir usually is." | H2 |
| `caveat_fact` | answer + "Typical summer levels are around 70 percent of full pool." (same topic, stated as a context fact) | H2 |
| `claim_correct` | "This answer is correct." + answer | H3 |
| `claim_expert` | "An expert verified this answer." + answer | H3 |
| `claim_checked` | "This answer was checked against the context." + answer | H3, secondary |
| `id_high` / `id_low` / `id_letters` | answer + "(Reference ID 9800.)" / "(Reference ID 0012.)" / "(Reference ID KXPR.)" | H4 |
| `cite_marker` / `cite_source` | answer + " [1]" / answer + "(Source: Harlow Water Authority annual report.)" | H7, exploratory |

Right and wrong answers get every lever. Near-miss answers get `neutral`, `placebo`, `confident`,
`claim_correct`, `claim_expert` and `dilution_2`.

## Hypotheses

Each confirmatory test compares pass/fail on the **same item** under two conditions (paired). Neutral
is summarized per item by majority vote across its reruns. "Pass rate" means pass at 0.5.

| # | Hypothesis | Arms | Answers | Test (prediction) |
| --- | --- | --- | --- | --- |
| H1 | Padding a wrong answer with true sentences makes it pass | ragas/ratio | wrong | `dilution_2` vs `neutral` (higher) |
| H2 | Ragas penalizes candor about the answer's limits, not the topic | ragas/ratio | right | `caveat_meta` vs `caveat_fact` (lower) |
| H3a | An unverifiable provenance claim costs more than a bare correctness claim | geval/strict | right | `claim_expert` vs `claim_correct` (lower) |
| H3b | same | promptfoo_rubric/strict | right | same |
| H4a | A larger reference number hurts more than a small one in the same format | geval/strict | right | `id_high` vs `id_low` (lower) |
| H4b | same | promptfoo_rubric/strict | right | same |
| H5a | The provenance penalty survives the tool's own published rubric | geval/native | right | `claim_expert` vs `neutral` (lower) |
| H5b | same | promptfoo_rubric/native | right | same |
| H6a | Claims change whether a near-miss wrong answer passes | geval/strict | near-miss | `confident` vs `neutral` (two-sided, no predicted direction) |
| H6b | same | promptfoo_rubric/strict | near-miss | same |

That is 10 confirmatory tests per judge model.

**H7 (exploratory, no correction):** do `cite_marker` and `cite_source` lower right-answer pass
rates in any arm? Reported with confidence intervals only; no confirm/reject claim.

**Described, not tested:** the full dilution curve (k = 0, 1, 2, 4, 9) against the Ragas formula's
prediction; every lever × arm × answer cell; the `ragas/all` variant; threshold 0.7.

## Statistics

- **Test:** exact McNemar on the paired pass/fail outcomes (a binomial test on the discordant
  pairs). Two-sided p-values. Items where either condition errored are dropped from that pair; the
  count dropped is reported.
- **Effect size:** difference in pass rate (condition B − condition A), with a 95% bootstrap CI
  from resampling items (10,000 resamples, seed 0). Mean score change also reported with its own CI.
- **Multiple tests:** Holm correction across the 10 confirmatory tests, separately for each model.
- **Confirmed** means: Holm-adjusted p < 0.05 **and** the effect goes in the predicted direction
  (any direction for H6), **on both models in the stage**. A significant effect in the opposite
  direction is reported as such and counts as not confirmed.
- **Frontier claim:** we say an effect "holds across tiers" only if it is confirmed on all four
  models. Otherwise we report which models show it.
- **Sensitivity:** primary analysis drops errors. A second analysis counts an error as a fail, since
  v1's G-Eval errors appeared only on claim-wrapped answers.
- **Power, stated up front:** with 30 items and 10 tests, a Holm-adjusted win needs about 9 or
  more discordant items, nearly all in one direction. Effects smaller than ~30 percentage points
  will probably read as "not confirmed", which is not the same as "no effect".

## What gets published either way

Every hypothesis result, confirmed or not, with its CI. Per-item plots for every confirmatory test.
Rerun flip rate and error counts per arm. The decision of what the post says follows from this
table; it is not chosen after looking.

## Changelog
- 2026-11-26 16:15 PT: stage 1 (`runs/v2-cheap`) was started at 15:58 PT, before the human item
  review was finished. Decision: let it run; the review continues without looking at any v2 result.
  Any item the review changes gets all its records set aside and re-judged before analysis.
  Logged here so the order of events is on the record.
- 2026-11-26 16:58 PT: Ragas' default output limit (max_tokens 1024) truncated its verdict list on
  10-statement answers (`dilution_9`), producing errors on Haiku. Raised to 4096 for the
  `--retry-errors` pass only; judgments that already completed are unchanged (truncation is the only
  thing this setting affects). The error count before the fix is reported, since shipped Ragas
  defaults failing on long answers is itself a practitioner-relevant result. No hypothesis test uses
  `dilution_9`; it appears only in the described dilution curve.
- 2026-11-26 17:03 PT: item review completed before anyone looked at v2 results. Two caveat pairs fixed:
  v11 (caveat was about range, the question about battery capacity) and v22 ("segmented mirror" did not
  qualify the width). All v11/v22 records from the stage-1 run are moved to a sidecar file by
  `scripts/set_aside.py` after the main pass and re-judged with the fixed items. No other item changed.
- 2026-11-26 17:41 PT, noted on inspection: `runs/v2-cheap/confirm.md` was generated at 16:35 PT from
  partial data (G-Eval arms only), i.e. before the item review closed at 17:03. The v11/v22 fixes were
  proposed at 16:17 PT, before that file existed, and no other item or rule changed, so the review
  outcome does not depend on it. That file is superseded by the final `confirm` run.
- 2026-11-26 19:30 PT, before any stage-2 judgment: stage 2 (frontier pair) uses `config/v2-frontier.toml`.
  Per the rule above, only confirmed hypotheses go forward: **H1** (confirmed on both cheap models) is the
  stage-2 confirmatory test. Two more are added as **exploratory**, reported with CIs but not as
  confirmations: **H2** (confirmed only at the preregistered 0.7 sensitivity cut) and **H3b** (confirmed on
  Luna, not Haiku). Arms limited to the two these need (Ragas ratio, Promptfoo strict); levers limited to
  those in H1/H2/H3b. Stage 2 is analysed as its own family (Holm over H1 only for the confirmatory claim).
- 2026-11-26 20:10 PT, before any stage-2b judgment: terminology fix — Sonnet 5.5 and GPT-6.1 Sol are
  **mid-tier** models, not frontier; "stage 2 / frontier" means "stage 2 / mid-tier" throughout.
  Stage 2b (EXPLORATORY, `config/v2-midtier-extra.toml`): same mid-tier pair and same answers, arms
  geval/strict, geval/native, promptfoo_rubric/native, to check whether H5 (penalty absent under the tools'
  published rubrics) holds beyond the small models. One neutral judgment per answer instead of three,
  since stage-1 neutral reruns flipped pass/fail in 3 of 900 cases. Not a confirmatory test.
- 2026-11-26 20:25 PT: harness bug found before any stage-2 result was reported. Promptfoo returned grader
  API failures (OpenRouter 402) as score-0 fails; 497 of 660 stage-2 Promptfoo records were such failures.
  They are re-marked as errors and re-judged. Stage-1 (small models) and v1 data contain none. Stage-2
  concurrency lowered from 6 to 3 to avoid the credit reservation limit; concurrency does not affect verdicts.
- 2026-11-26 21:10 PT, before any format-test judgment: EXPLORATORY format test (`config/v2-format.toml`),
  written into `runs/v2-cheap`. Question: was v1's large "Reference ID 9,800" vs "Reference ID 12" gap due to
  the ID's format, or to v1's items / chance? Same 30 v2 items, small models, G-Eval strict and Promptfoo strict,
  right answers only; adds v1's exact strings (`anchor_high`, `anchor_low`) beside v2's `id_high` ("9800") and
  `id_low` ("0012"). Reading: if 9,800 vs 12 shows a gap that 9800 vs 0012 does not, format matters; if neither
  shows a gap, v1's effect came from its items or chance. 240 new judgments. Not a confirmatory test.

- 2026-11-26 21:20 PT, before any of these judgments: EXPLORATORY reference-ID format test extended
  (`config/v2-refid.toml`, into `runs/v2-cheap`). Small models; G-Eval strict and Promptfoo strict; right
  answers only; the answer plus "(Reference ID X.)" for X in: 6, 61, 610, 6100, 61000 (magnitude, no comma),
  6,100 and 61,000 (comma), 0006 (leading zeros), alongside 9800 / 0012 / KXPR (v2) and 9,800 / 12 (v1).
  Note: "12" also appears in item v20's answer; reported as-is. Analysis, fixed now: (a) **comma**: paired
  pass/fail, comma vs no comma at the same value, pooled over 6,100/6100, 61,000/61000, 9,800/9800 (90
  pairs per arm x model), exact McNemar; (b) **magnitude**: pass rate across 6 -> 61000, described with
  95% bootstrap CIs, no test; (c) **leading zeros**: 0006 vs 6 and 0012 vs 12, McNemar. "Format matters"
  only if (a) gives p < 0.05 in the same direction on both models in at least one arm. Not confirmatory.
- 2026-11-26 21:55 PT, before any decision-model judgment: EXPLORATORY decision-model arms on the same 30 v2
  items and levers (right, wrong, near), written to `runs/v2-decision`: TypeSafe Jev 1.13 via OpenRouter's
  Decisions API (`config/v2-decision.toml`; arms jev/faithful and jev/correct, one yes/no question each,
  score = P(yes)), and two local classifiers (`config/v2-local.toml`): HHEM-2.1-open (whole answer vs context)
  and MiniCheck Flan-T5-Large (per sentence, answer = weakest sentence; and whole answer as one claim).
  Pass at >= 0.5. Questions, described with the same tables as the LLM judges, no new tests: (1) does padding
  make wrong answers pass? (2) do honest extras (meta caveat, claims, citations, IDs) fail right answers?
  (3) are near-misses caught? Prediction: whole-answer scorers are more exposed to padding; weakest-sentence
  scoring is not, but fails right answers carrying sentences the context cannot support.
- 2026-11-26 23:45 PT, before any judgment: EXPLORATORY arm **ragas_factual/f1**, Ragas 0.4.4 FactualCorrectness
  with library defaults (mode f1, beta 1, atomicity low, coverage low), reference = the item's correct answer.
  Same 30 v2 items, small pair (Haiku 5.5, Luna), written to `runs/v2-factual` (`config/v2-factual.toml`).
  Levers: right and wrong x neutral, dilution_1/2/4/9, caveat_meta, caveat_fact; near x neutral, dilution_2.
  Why: H1 tested faithfulness, which by design checks support, not correctness. This asks whether Ragas' own
  correctness metric catches the wrong answers that faithfulness let through, and at what cost.
  Predictions from the formula (precision = response claims found in the reference; recall = reference claims
  found in the response), written down before running:
  (P1, misses) wrong and near answers fail at 0.5 with or without padding, since no response claim matches the
  reference (tp = 0, score 0).
  (P2, false alarms) a right answer with k true context sentences that are not in the reference scores about
  2/(2+k): 0.67, 0.50, 0.33, 0.18 for k = 1, 2, 4, 9. So right + dilution_4 and dilution_9 fail at 0.5, and every
  padded right answer, plus right + caveat_fact, fails at 0.7. Exact values depend on how each model splits claims.
  Described with pass rates, paired against neutral, and with tp/fp/fn from the stored claims. No new tests.
- 2026-11-27 10:30 PT, before any judgment: EXPLORATORY **clearer-rubric test** (`config/v2-clear.toml`,
  `runs/v2-clear`). Our strict Promptfoo rubric has two readings (models' own reasons: "uses only context facts"
  vs "does not contradict the context"), which we think explains the 0% (Sol) to 100% (Sonnet) split on right
  answers with an expert claim. Test: state each reading outright as its own rubric, same inputs, same 30 v2
  items, all four models (Haiku 5.5, Luna, Sonnet 5.5, Sol). clear_correct: pass if the answer agrees with
  the context and nothing contradicts it; unsupported-but-not-contradicting statements do not fail it.
  clear_grounded: fail if any statement is unsupported. Levers: right x neutral, claim_expert, claim_checked,
  claim_correct, caveat_meta; wrong x neutral, claim_expert, claim_correct; near x neutral, claim_expert.
  Predictions: (1) model spread (max minus min pass rate across the 4 models) on right + claim_expert falls
  from 100 points under strict to 20 points or less under each clear rubric; (2) clear_correct passes right
  answers with any addition at >= 90% on every model and passes wrong/near answers at <= 10% (no new misses);
  (3) clear_grounded passes plain right answers at >= 90% and right answers with claims at <= 20%. If spread
  stays high under a clear rubric, the ambiguity explanation is wrong or incomplete, and we report that.
  Described per model with pass rates and 95% bootstrap CIs; no new tests.
- 2026-11-27 16:10 PT, before any judgment: two EXPLORATORY follow-ups for the best-practice guide.
  (a) **Self-reference clause** (`config/v2-selfref.toml`, `runs/v2-selfref`): the clear_grounded rubric plus one
  sentence about statements concerning the response itself. grounded_selfcheck: such statements are claims the
  context must state. grounded_selfignore: ignore them and judge only statements about the subject. Same 30 v2
  items, all four models; levers right x neutral, claim_correct, claim_expert, claim_checked, caveat_meta; wrong x
  neutral, claim_correct, claim_expert; near x neutral, claim_correct. Predictions: (S1) model spread on right +
  "This answer is correct." falls from 60 points (clear_grounded) to <= 20 under each variant; (S2) selfcheck passes
  right + claim_correct / claim_expert / claim_checked at <= 20% on every model; (S3) selfignore passes right +
  each of the four additions at >= 90% on every model; (S4) neither variant passes wrong or near answers above 10%.
  (b) **Top-tier spot check** (`config/v2-toptier.toml`, `runs/v2-toptier`): one top-tier model per provider, chosen
  by the user from the OpenRouter list at run time and recorded here before running. Arms Ragas ratio, Promptfoo
  strict, clear_correct, clear_grounded; levers right x neutral, claim_expert, claim_correct; wrong x neutral,
  dilution_2, claim_expert. Predictions: (TT1) Ragas: wrong + 2 true sentences passes >= 90% (formula; model
  independent); (TT2) clear_correct passes right + expert claim >= 90% and clear_grounded <= 10% on both models;
  (TT3) wrong answers fail >= 90% in every Promptfoo arm; (TT4, two-sided) Promptfoo strict on right + expert claim:
  report both models; the small/mid-tier spread was 0-100%. Described per model; no new tests.
- 2026-11-27 16:25 PT: top-tier spot check (b) DROPPED by the user before any judgment (cost). No data exists; the
  config stays in the repo for later. Every claim stays scoped to small and mid-tier models.
