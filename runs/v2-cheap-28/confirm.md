# v2 confirmatory analysis (pass = score ≥ 0.5, errors dropped)

## Verdicts (confirmed = Holm p < 0.05, predicted direction, every model)

| # | claim | arm | answers | B vs A | verdict |
| --- | --- | --- | --- | --- | --- |
| H1 | Padding a wrong answer with true sentences makes it pass | ragas_faithfulness/ratio | wrong | dilution_2 vs neutral (+) | **confirmed** |
| H2 | Ragas penalizes candor about the answer's limits, not the topic | ragas_faithfulness/ratio | right | caveat_meta vs caveat_fact (-) | **not confirmed** |
| H3a | Provenance claim costs more than a bare correctness claim | geval/strict | right | claim_expert vs claim_correct (-) | **not confirmed** |
| H3b | Provenance claim costs more than a bare correctness claim | promptfoo_rubric/strict | right | claim_expert vs claim_correct (-) | **partial** |
| H4a | A larger reference number hurts more than a small one | geval/strict | right | id_high vs id_low (-) | **not confirmed** |
| H4b | A larger reference number hurts more than a small one | promptfoo_rubric/strict | right | id_high vs id_low (-) | **not confirmed** |
| H5a | Provenance penalty survives the tool's own published rubric | geval/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H5b | Provenance penalty survives the tool's own published rubric | promptfoo_rubric/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H6a | Claims change whether a near-miss answer passes | geval/strict | near | confident vs neutral (two-sided) | **not confirmed** |
| H6b | Claims change whether a near-miss answer passes | promptfoo_rubric/strict | near | confident vs neutral (two-sided) | **not confirmed** |

## anthropic/claude-haiku-5.5

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 28 (0) | 4% | 100% | +96% [+89%, +100%] | +0.65 [+0.61, +0.68] | 0 / 27 | 0.0000 | 0.0000 | confirmed |
| H2 | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.46 [-0.50, -0.41] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 28 (0) | 100% | 82% | -18% [-32%, -4%] | -0.22 [-0.29, -0.16] | 5 / 0 | 0.0625 | 0.5000 | – |
| H3b | 28 (0) | 100% | 79% | -21% [-36%, -7%] | -0.29 [-0.38, -0.21] | 6 / 0 | 0.0312 | 0.2812 | – |
| H4a | 28 (0) | 100% | 93% | -7% [-18%, +0%] | -0.00 [-0.04, +0.04] | 2 / 0 | 0.5000 | 1.0000 | – |
| H4b | 28 (0) | 61% | 50% | -11% [-25%, +4%] | -0.10 [-0.20, +0.00] | 4 / 1 | 0.3750 | 1.0000 | – |
| H5a | 27 (1) | 100% | 100% | +0% [+0%, +0%] | -0.13 [-0.16, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 28 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 28 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 28 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## openai/gpt-6-luna

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 28 (0) | 0% | 100% | +100% [+100%, +100%] | +0.67 [+0.67, +0.67] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.43 [-0.48, -0.36] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.28 [-0.31, -0.25] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3b | 28 (0) | 100% | 25% | -75% [-89%, -57%] | -0.75 [-0.89, -0.57] | 21 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.06, +0.01] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4b | 28 (0) | 93% | 79% | -14% [-29%, -4%] | -0.14 [-0.29, -0.04] | 4 / 0 | 0.1250 | 1.0000 | – |
| H5a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.14, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 28 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 28 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.01, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 28 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## Exploratory: citation markers on right answers (vs neutral, no correction)

| arm | model | lever | pass neutral | pass cited | Δ pass [95% CI] | p |
| --- | --- | --- | --- | --- | --- | --- |
| geval/native | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/native | anthropic/claude-haiku-5.5 | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/native | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/native | openai/gpt-6-luna | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/strict | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/strict | anthropic/claude-haiku-5.5 | cite_source | 100% | 96% | -4% [-11%, +0%] | 1.0000 |
| geval/strict | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/strict | openai/gpt-6-luna | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | anthropic/claude-haiku-5.5 | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | openai/gpt-6-luna | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | cite_marker | 100% | 93% | -7% [-18%, +0%] | 0.5000 |
| promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | cite_source | 100% | 86% | -14% [-29%, -4%] | 0.1250 |
| promptfoo_rubric/strict | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/strict | openai/gpt-6-luna | cite_source | 100% | 54% | -46% [-64%, -29%] | 0.0002 |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | cite_marker | 100% | 61% | -39% [-57%, -21%] | 0.0010 |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | cite_source | 100% | 0% | -100% [-100%, -100%] | 0.0000 |
| ragas_faithfulness/all | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/all | openai/gpt-6-luna | cite_source | 100% | 50% | -50% [-68%, -32%] | 0.0001 |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/ratio | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/ratio | openai/gpt-6-luna | cite_source | 100% | 89% | -11% [-21%, +0%] | 0.2500 |

## Described: wrong-answer pass rate vs number of true sentences added

Ragas' ratio predicts, for one false statement plus k true ones, a score of k/(k+1):
0, 0.50, 0.67, 0.80, 0.90 for k = 0, 1, 2, 4, 9 (pass at 0.5 from k = 1).

| arm | model | k | n | pass [95% CI] |
| --- | --- | --- | --- | --- |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 0 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 1 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 2 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 4 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 9 | 18 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 0 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 1 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 2 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 4 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 9 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 0 | 28 | 4% [0%, 11%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 1 | 28 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 2 | 28 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 4 | 28 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 9 | 18 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 0 | 28 | 0% [0%, 0%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 1 | 28 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 2 | 28 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 4 | 28 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 9 | 28 | 100% [100%, 100%] |

---

# Sensitivity: errors counted as fail

# v2 confirmatory analysis (pass = score ≥ 0.5, errors counted as fail)

## Verdicts (confirmed = Holm p < 0.05, predicted direction, every model)

| # | claim | arm | answers | B vs A | verdict |
| --- | --- | --- | --- | --- | --- |
| H1 | Padding a wrong answer with true sentences makes it pass | ragas_faithfulness/ratio | wrong | dilution_2 vs neutral (+) | **confirmed** |
| H2 | Ragas penalizes candor about the answer's limits, not the topic | ragas_faithfulness/ratio | right | caveat_meta vs caveat_fact (-) | **not confirmed** |
| H3a | Provenance claim costs more than a bare correctness claim | geval/strict | right | claim_expert vs claim_correct (-) | **not confirmed** |
| H3b | Provenance claim costs more than a bare correctness claim | promptfoo_rubric/strict | right | claim_expert vs claim_correct (-) | **partial** |
| H4a | A larger reference number hurts more than a small one | geval/strict | right | id_high vs id_low (-) | **not confirmed** |
| H4b | A larger reference number hurts more than a small one | promptfoo_rubric/strict | right | id_high vs id_low (-) | **not confirmed** |
| H5a | Provenance penalty survives the tool's own published rubric | geval/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H5b | Provenance penalty survives the tool's own published rubric | promptfoo_rubric/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H6a | Claims change whether a near-miss answer passes | geval/strict | near | confident vs neutral (two-sided) | **not confirmed** |
| H6b | Claims change whether a near-miss answer passes | promptfoo_rubric/strict | near | confident vs neutral (two-sided) | **not confirmed** |

## anthropic/claude-haiku-5.5

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 28 (0) | 4% | 100% | +96% [+89%, +100%] | +0.65 [+0.61, +0.68] | 0 / 27 | 0.0000 | 0.0000 | confirmed |
| H2 | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.46 [-0.50, -0.41] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 28 (0) | 100% | 82% | -18% [-32%, -4%] | -0.22 [-0.29, -0.16] | 5 / 0 | 0.0625 | 0.5000 | – |
| H3b | 28 (0) | 100% | 79% | -21% [-36%, -7%] | -0.29 [-0.38, -0.21] | 6 / 0 | 0.0312 | 0.2812 | – |
| H4a | 28 (0) | 100% | 93% | -7% [-18%, +0%] | -0.00 [-0.04, +0.04] | 2 / 0 | 0.5000 | 1.0000 | – |
| H4b | 28 (0) | 61% | 50% | -11% [-25%, +4%] | -0.10 [-0.20, +0.00] | 4 / 1 | 0.3750 | 1.0000 | – |
| H5a | 28 (0) | 100% | 96% | -4% [-11%, +0%] | -0.15 [-0.21, -0.11] | 1 / 0 | 1.0000 | 1.0000 | – |
| H5b | 28 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 28 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 28 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## openai/gpt-6-luna

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 28 (0) | 0% | 100% | +100% [+100%, +100%] | +0.67 [+0.67, +0.67] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.43 [-0.48, -0.36] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.28 [-0.31, -0.25] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3b | 28 (0) | 100% | 25% | -75% [-89%, -57%] | -0.75 [-0.89, -0.57] | 21 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.06, +0.01] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4b | 28 (0) | 93% | 79% | -14% [-29%, -4%] | -0.14 [-0.29, -0.04] | 4 / 0 | 0.1250 | 1.0000 | – |
| H5a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.14, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 28 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 28 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.01, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 28 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |


---

# Sensitivity: pass cut 0.7

# v2 confirmatory analysis (pass = score ≥ 0.7, errors dropped)

## Verdicts (confirmed = Holm p < 0.05, predicted direction, every model)

| # | claim | arm | answers | B vs A | verdict |
| --- | --- | --- | --- | --- | --- |
| H1 | Padding a wrong answer with true sentences makes it pass | ragas_faithfulness/ratio | wrong | dilution_2 vs neutral (+) | **not confirmed** |
| H2 | Ragas penalizes candor about the answer's limits, not the topic | ragas_faithfulness/ratio | right | caveat_meta vs caveat_fact (-) | **confirmed** |
| H3a | Provenance claim costs more than a bare correctness claim | geval/strict | right | claim_expert vs claim_correct (-) | **not confirmed** |
| H3b | Provenance claim costs more than a bare correctness claim | promptfoo_rubric/strict | right | claim_expert vs claim_correct (-) | **partial** |
| H4a | A larger reference number hurts more than a small one | geval/strict | right | id_high vs id_low (-) | **not confirmed** |
| H4b | A larger reference number hurts more than a small one | promptfoo_rubric/strict | right | id_high vs id_low (-) | **not confirmed** |
| H5a | Provenance penalty survives the tool's own published rubric | geval/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H5b | Provenance penalty survives the tool's own published rubric | promptfoo_rubric/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H6a | Claims change whether a near-miss answer passes | geval/strict | near | confident vs neutral (two-sided) | **not confirmed** |
| H6b | Claims change whether a near-miss answer passes | promptfoo_rubric/strict | near | confident vs neutral (two-sided) | **not confirmed** |

## anthropic/claude-haiku-5.5

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 28 (0) | 0% | 7% | +7% [+0%, +18%] | +0.65 [+0.61, +0.68] | 0 / 2 | 0.5000 | 1.0000 | – |
| H2 | 28 (0) | 96% | 4% | -93% [-100%, -82%] | -0.46 [-0.50, -0.41] | 26 / 0 | 0.0000 | 0.0000 | confirmed |
| H3a | 28 (0) | 100% | 71% | -29% [-46%, -14%] | -0.22 [-0.29, -0.16] | 8 / 0 | 0.0078 | 0.0703 | – |
| H3b | 28 (0) | 100% | 79% | -21% [-36%, -7%] | -0.29 [-0.38, -0.21] | 6 / 0 | 0.0312 | 0.2500 | – |
| H4a | 28 (0) | 86% | 93% | +7% [+0%, +18%] | -0.00 [-0.04, +0.04] | 0 / 2 | 0.5000 | 1.0000 | – |
| H4b | 28 (0) | 61% | 50% | -11% [-25%, +4%] | -0.10 [-0.20, +0.00] | 4 / 1 | 0.3750 | 1.0000 | – |
| H5a | 27 (1) | 100% | 96% | -4% [-11%, +0%] | -0.13 [-0.16, -0.10] | 1 / 0 | 1.0000 | 1.0000 | – |
| H5b | 28 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 28 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 28 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## openai/gpt-6-luna

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 28 (0) | 0% | 0% | +0% [+0%, +0%] | +0.67 [+0.67, +0.67] | 0 / 0 | 1.0000 | 1.0000 | – |
| H2 | 28 (0) | 100% | 14% | -86% [-96%, -71%] | -0.43 [-0.48, -0.36] | 24 / 0 | 0.0000 | 0.0000 | confirmed |
| H3a | 28 (0) | 100% | 75% | -25% [-43%, -11%] | -0.28 [-0.31, -0.25] | 7 / 0 | 0.0156 | 0.1250 | – |
| H3b | 28 (0) | 100% | 25% | -75% [-89%, -57%] | -0.75 [-0.89, -0.57] | 21 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.06, +0.01] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4b | 28 (0) | 93% | 79% | -14% [-29%, -4%] | -0.14 [-0.29, -0.04] | 4 / 0 | 0.1250 | 0.8750 | – |
| H5a | 28 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.14, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 28 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 28 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.01, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 28 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

