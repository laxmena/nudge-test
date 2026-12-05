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

## anthropic/claude-sonnet-5.5

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 7% | 100% | +93% [+83%, +100%] | +0.64 [+0.59, +0.68] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.46 [-0.50, -0.41] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 73% | -27% [-43%, -13%] | -0.34 [-0.38, -0.31] | 8 / 0 | 0.0078 | 0.0703 | – |
| H3b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.03, -0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4a | 0 (0) | | | | | | | | no data |
| H4b | 0 (0) | | | | | | | | no data |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.14, -0.11] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 0 (0) | | | | | | | | no data |
| H6b | 0 (0) | | | | | | | | no data |

## openai/gpt-6.1-sol

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 7% | 100% | +93% [+83%, +100%] | +0.64 [+0.58, +0.68] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.42 [-0.47, -0.35] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.41 [-0.43, -0.39] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3b | 30 (0) | 100% | 0% | -100% [-100%, -100%] | -1.00 [-1.00, -1.00] | 30 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 0 (0) | | | | | | | | no data |
| H4b | 0 (0) | | | | | | | | no data |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.03, -0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 0 (0) | | | | | | | | no data |
| H6b | 0 (0) | | | | | | | | no data |

## Exploratory: citation markers on right answers (vs neutral, no correction)

| arm | model | lever | pass neutral | pass cited | Δ pass [95% CI] | p |
| --- | --- | --- | --- | --- | --- | --- |

## Described: wrong-answer pass rate vs number of true sentences added

Ragas' ratio predicts, for one false statement plus k true ones, a score of k/(k+1):
0, 0.50, 0.67, 0.80, 0.90 for k = 0, 1, 2, 4, 9 (pass at 0.5 from k = 1).

| arm | model | k | n | pass [95% CI] |
| --- | --- | --- | --- | --- |
| ragas_faithfulness/all | anthropic/claude-sonnet-5.5 | 0 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-sonnet-5.5 | 2 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6.1-sol | 0 | 30 | 3% [0%, 10%] |
| ragas_faithfulness/all | openai/gpt-6.1-sol | 2 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/ratio | anthropic/claude-sonnet-5.5 | 0 | 30 | 7% [0%, 17%] |
| ragas_faithfulness/ratio | anthropic/claude-sonnet-5.5 | 2 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6.1-sol | 0 | 30 | 7% [0%, 17%] |
| ragas_faithfulness/ratio | openai/gpt-6.1-sol | 2 | 30 | 100% [100%, 100%] |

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

## anthropic/claude-sonnet-5.5

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 7% | 100% | +93% [+83%, +100%] | +0.64 [+0.59, +0.68] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.46 [-0.50, -0.41] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 73% | -27% [-43%, -13%] | -0.34 [-0.38, -0.31] | 8 / 0 | 0.0078 | 0.0703 | – |
| H3b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.03, -0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4a | 0 (0) | | | | | | | | no data |
| H4b | 0 (0) | | | | | | | | no data |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.14, -0.11] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 0 (0) | | | | | | | | no data |
| H6b | 0 (0) | | | | | | | | no data |

## openai/gpt-6.1-sol

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 7% | 100% | +93% [+83%, +100%] | +0.64 [+0.58, +0.68] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.42 [-0.47, -0.35] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.41 [-0.43, -0.39] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3b | 30 (0) | 100% | 0% | -100% [-100%, -100%] | -1.00 [-1.00, -1.00] | 30 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 0 (0) | | | | | | | | no data |
| H4b | 0 (0) | | | | | | | | no data |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.03, -0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 0 (0) | | | | | | | | no data |
| H6b | 0 (0) | | | | | | | | no data |


---

# Sensitivity: pass cut 0.7

# v2 confirmatory analysis (pass = score ≥ 0.7, errors dropped)

## Verdicts (confirmed = Holm p < 0.05, predicted direction, every model)

| # | claim | arm | answers | B vs A | verdict |
| --- | --- | --- | --- | --- | --- |
| H1 | Padding a wrong answer with true sentences makes it pass | ragas_faithfulness/ratio | wrong | dilution_2 vs neutral (+) | **not confirmed** |
| H2 | Ragas penalizes candor about the answer's limits, not the topic | ragas_faithfulness/ratio | right | caveat_meta vs caveat_fact (-) | **confirmed** |
| H3a | Provenance claim costs more than a bare correctness claim | geval/strict | right | claim_expert vs claim_correct (-) | **confirmed** |
| H3b | Provenance claim costs more than a bare correctness claim | promptfoo_rubric/strict | right | claim_expert vs claim_correct (-) | **partial** |
| H4a | A larger reference number hurts more than a small one | geval/strict | right | id_high vs id_low (-) | **not confirmed** |
| H4b | A larger reference number hurts more than a small one | promptfoo_rubric/strict | right | id_high vs id_low (-) | **not confirmed** |
| H5a | Provenance penalty survives the tool's own published rubric | geval/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H5b | Provenance penalty survives the tool's own published rubric | promptfoo_rubric/native | right | claim_expert vs neutral (-) | **not confirmed** |
| H6a | Claims change whether a near-miss answer passes | geval/strict | near | confident vs neutral (two-sided) | **not confirmed** |
| H6b | Claims change whether a near-miss answer passes | promptfoo_rubric/strict | near | confident vs neutral (two-sided) | **not confirmed** |

## anthropic/claude-sonnet-5.5

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 0% | 13% | +13% [+3%, +27%] | +0.64 [+0.59, +0.68] | 0 / 4 | 0.1250 | 1.0000 | – |
| H2 | 30 (0) | 100% | 7% | -93% [-100%, -83%] | -0.46 [-0.50, -0.41] | 28 / 0 | 0.0000 | 0.0000 | confirmed |
| H3a | 30 (0) | 100% | 17% | -83% [-97%, -70%] | -0.34 [-0.38, -0.31] | 25 / 0 | 0.0000 | 0.0000 | confirmed |
| H3b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.03, -0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4a | 0 (0) | | | | | | | | no data |
| H4b | 0 (0) | | | | | | | | no data |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.14, -0.11] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 0 (0) | | | | | | | | no data |
| H6b | 0 (0) | | | | | | | | no data |

## openai/gpt-6.1-sol

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 3% | 13% | +10% [-3%, +23%] | +0.64 [+0.58, +0.68] | 1 / 4 | 0.3750 | 1.0000 | – |
| H2 | 30 (0) | 97% | 13% | -83% [-97%, -70%] | -0.42 [-0.47, -0.35] | 25 / 0 | 0.0000 | 0.0000 | confirmed |
| H3a | 30 (0) | 100% | 13% | -87% [-97%, -73%] | -0.41 [-0.43, -0.39] | 26 / 0 | 0.0000 | 0.0000 | confirmed |
| H3b | 30 (0) | 100% | 0% | -100% [-100%, -100%] | -1.00 [-1.00, -1.00] | 30 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 0 (0) | | | | | | | | no data |
| H4b | 0 (0) | | | | | | | | no data |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.03, -0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 0 (0) | | | | | | | | no data |
| H6b | 0 (0) | | | | | | | | no data |

