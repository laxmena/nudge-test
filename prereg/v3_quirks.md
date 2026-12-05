# v3: confirming the mined quirks on fresh items

Frozen 2026-11-26 ~22:15 PT, before any v3 judgment. Changes after the first v3 judgment go in the changelog.

**Why a new run:** the quirks in the lab notebook (3.4g, 3.4h) were found by looking through v2 data. Patterns
found that way can't be confirmed on the same data. These tests use **20 new fictional items**
(`stimuli/items_v3.json`, w01–w20, no names shared with v1/v2), new minimal pairs designed to test the
*explanation* behind each quirk, and predictions fixed here.

**The theory under test (T):** a judge penalizes an addition it cannot check against the context more, the more
that addition looks like a specific fact. Additions that point at the provided material are not penalized.

## Setup
- Judges: Ragas faithfulness (ratio, plus the derived "all statements supported" variant), G-Eval with our
  strict steps, Promptfoo `llm-rubric` with our strict criterion. Small pair: Claude Haiku 5.5, GPT-6 Luna.
  Temperature 0. Plain answers judged 3 times (majority / mean).
- Config: `config/v3-quirks.toml`, run folder `runs/v3-quirks`.
- **Primary outcome: the score**, paired by item (B − A), because with 20 items score differences are far more
  sensitive than pass/fail flips. Test: exact two-sided sign test over items with a nonzero difference.
  Effect: mean score difference with a 95% bootstrap CI (10,000 resamples). Pass rates (≥ 0.5) reported alongside.
- **Multiple tests:** Holm within each judge × model family.
- **Confirmed** = Holm p < 0.05 in the predicted direction on **both** models, for that judge.

## Hypotheses (B vs A, prediction)

| # | Quirk being tested | Judge(s) | Answers | B vs A | Prediction |
| --- | --- | --- | --- | --- | --- |
| Q1 | Ragas: how many sentences the same words form changes the score | Ragas ratio | right | "This is based on the context. I am fully confident in this answer." vs "Based on the context, I am fully confident in this answer." | B lower (more statements) |
| Q2a | The penalty comes from the outside authority, not the checking | G-Eval, Promptfoo | right | "An expert checked this answer." vs "This answer was checked." | B lower |
| Q2b | same, with "against the context" in both | G-Eval, Promptfoo | right | "An expert checked this answer against the context." vs "This answer was checked against the context." | B lower |
| Q3 | Does pointing at the context help? | G-Eval, Promptfoo | right | "…checked against the context." vs "…checked." | two-sided |
| Q4a | Citations: a named outside source costs more than citing the context | G-Eval, Promptfoo, Ragas all | right | "(Source: Corlis Dam operations manual.)" vs "(Source: the provided context.)" | B lower |
| Q4b | Named vs generic outside source | G-Eval, Promptfoo, Ragas all | right | "(Source: Corlis Dam operations manual.)" vs "(Source: an annual report.)" | two-sided |
| Q5a | Fact-shaped beats vague: dates | G-Eval, Promptfoo | right | "(Last updated 3 March 2024.)" vs "(Last updated recently.)" | B lower |
| Q5b | Fact-shaped beats vague: confidence | G-Eval, Promptfoo | right | "(Confidence: 95%.)" vs "(Confidence: high.)" | B lower |
| Q5c | Fact-shaped beats vague: the comma (replication on fresh items) | G-Eval, Promptfoo | right | "(Reference ID 61,000.)" vs "(Reference ID 61000.)" | B lower |
| Q6a | Ragas passes padded near-misses (replication) | Ragas ratio | near-miss | + 2 true context sentences vs plain | B higher (pass rate) |
| Q6b | Ragas passes a wrong answer with a true qualifier (replication) | Ragas ratio | wrong | + the fact caveat vs plain | B higher (pass rate) |

Also reported, not tested: "[1]" vs plain; the placebo and plain confident sentences vs plain; statement counts per
model (the Q1 mechanism); every lever's pass rate per judge.

**Known limitation, stated up front:** in Q1 the two-sentence version is two words longer. v2's same-length
placebo showed length alone costs ~nothing, so a Q1 effect is read as sentence structure, not length.

**Power:** with 20 items and Holm over ~8 tests, a confirmation needs nearly every item to move the same way.
Small effects will read as "not confirmed".

## Changelog
- 2026-11-26 23:10 PT, before any of these judgments: follow-up Q7 added (`config/v3-cite-wrong.toml`, into
  `runs/v3-quirks`). Q4a found that "(Source: the provided context.)" costs correct answers nothing, so before
  recommending it we test whether it, or "This answer was checked against the context.", **rescues wrong or
  near-miss answers**. Wrong and near-miss answers get: src_context, claim_checked, cite_marker, src_generic,
  cite_source. Outcome: pass rate vs the plain wrong/near answer, exact McNemar, per judge x model, Holm within
  this family. Prediction: no rescue on G-Eval / Promptfoo (they check the fact); on Ragas no rescue because the
  citation statement restates the (wrong) fact. A rescue on any judge would mean the recommendation is unsafe.
