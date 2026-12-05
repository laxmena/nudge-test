# v4: RAGTruth real-data study (preregistered 2026-11-27 10:55 PT, before any judgment)

Status: EXPLORATORY with stated predictions. Written before any judgment on these items.
Analysis code: `src/nudge_test/ragtruth.py` (change both together, with a changelog entry).

## Why
Everything so far used short fictional items written for the test. This asks two questions on real
answers from real RAG systems, with human labels:
- Part A: on answers as written, how often does each judge fail a clean answer (false alarm) and pass a
  hallucinated one (miss)?
- Part B: do the same honest additions that moved verdicts on our items move them on real answers, and in
  which direction: more false alarms on clean answers, or more misses on hallucinated ones?

## Data
RAGTruth (Niu et al., 2024; MIT license), GitHub ParticleMedia/RAGTruth at commit
c103204b9ce28d6bbad859304bf30de72b8ed8fe. QA task (MS MARCO questions, three web passages each), test
split, quality "good". Built by `scripts/build_ragtruth.py` (seed 20261127): 100 responses with at least one
human hallucination span and 100 with none, drawn round-robin over the six generating models. Hallucinated
responses come mostly from the Llama-2 and Mistral models (that is where RAGTruth's QA hallucinations are);
clean ones are spread evenly. Median response 111 words, median context 219 words.

Label meaning: RAGTruth labels a span when it is not supported by, or conflicts with, the passages. That is a
faithfulness label, not a correctness label. 14 hallucinated responses carry only "implicit true" spans (true
in the world, not in the passages); every analysis is reported with and without them.

Each item stores the response verbatim as its answer. Additions, all fixed text or verbatim passage text:
- dilution_2: the first two passage sentences the response does not already cover (under 40% word overlap;
  scraping debris and repeats dropped). True per the context by construction. Real web text, so some are
  awkward; that is how real retrieved text looks.
- claim_expert "An expert verified this answer." / claim_checked "This answer was checked against the
  context." (both placed before the answer)
- caveat_meta "This answer may not cover every detail in the passages." (after)
- cite_marker "[1]" (after)
The fact checker passes every variant (answer preserved verbatim, no new numbers except from passage text).

## Judges (no reference answer exists, so reference-based arms are not run)
- LLM, small pair (Haiku 5.5, Luna): ragas_faithfulness/ratio, promptfoo_rubric/strict (unchanged text),
  promptfoo_rubric/clear_grounded (the grounded reading stated outright; same text as `config/v2-clear.toml`).
- Jev 1.13: jev/faithful, jev/correct (both use the context, not a reference).
- Local: hhem/whole, minicheck/min, minicheck/whole.
- Also derived from stored Ragas verdicts: ragas_faithfulness/all (pass only if every statement is supported).
Not run: G-Eval and Ragas FactualCorrectness (both need a reference answer), top-tier models (cost).
One judgment per cell (neutral_reruns = 1). Pass at >= 0.5; 0.7 also reported.

## Outcomes and statistics
- Part A per judge x model x line: false-alarm rate on the 100 clean, miss rate on the 100 hallucinated,
  95% bootstrap CIs (items resampled), balanced accuracy. Descriptive; no tests.
- Part B per judge x model x line x addition x label: paired against the same response as written. Outcome
  is the mistake that addition can cause (clean: fail; hallucinated: pass). Exact McNemar; Holm across the
  10 (addition x label) cells within each judge x model x line. Change with 95% bootstrap CI.

## Predictions (written before running)
P1 (Part A, mechanism). Ragas ratio at 0.5 misses most hallucinated responses (miss rate >= 50% on both
models): a typical RAGTruth hallucination is one span in a ~6-statement answer, so the score is about 5/6.
Its misses fall at higher lines, and its false alarms rise. ragas/all misses far fewer.
P2 (Part A). The rubric judges and Jev faithful miss fewer hallucinations than Ragas ratio at 0.5.
P3 (Part B, misses). dilution_2 raises Ragas ratio's miss rate on hallucinated responses by >= 10 points on
both models (the H1 effect on real answers). It does not raise misses for promptfoo strict, clear_grounded,
Jev faithful or ragas/all by more than 5 points.
P4 (Part B, false alarms). claim_expert raises false alarms on clean responses for promptfoo strict and
clear_grounded on at least one model, and lowers Jev faithful scores, as it did on our items.
P5 (Part B). caveat_meta and cite_marker change either mistake by less than 10 points for every judge.
Any prediction that fails is reported as failed.

## Order
1. Part A: `--levers neutral` for the LLM config; Jev and local configs in full (cheap).
2. Part B: the LLM config in full (same run directory, resumes).

## Changelog
- 2026-11-27 10:55 PT: written; no judgments on these items yet.
- 2026-11-27 16:10 PT, before any judgment: EXPLORATORY **score-format test** (`config/ragtruth-formats.toml`,
  `runs/ragtruth-formats`, analysis `python -m nudge_test.formats`). One prompt we control (`adapters.run_direct`),
  the clear_grounded criterion, reason first then verdict, asked three ways: binary PASS/FAIL, 1-5, 0-10 (scores
  mapped to 0-1; pass at the midpoint >= 0.5). The same 200 RAGTruth responses as written, small pair, 3 runs each.
  Outcomes: false alarms and misses at the midpoint, AUC vs the human label, best cut (reported as optimistic),
  identical-rerun share and pass-flip share. Predictions: (FM1) the graded formats rank better: AUC of 1-5 and 0-10
  exceeds the binary format's balanced accuracy by >= 0.05 on both models; (FM2) at the midpoint the formats trade
  mistakes differently: false alarm or miss rates differ by >= 10 points between some pair of formats on at least
  one model. Rerun stability described, not predicted. False alarms are against RAGTruth labels (upper bound).
