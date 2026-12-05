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
| H1 | 30 (0) | 7% | 100% | +93% [+83%, +100%] | +0.64 [+0.60, +0.68] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.47 [-0.50, -0.42] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 80% | -20% [-37%, -7%] | -0.23 [-0.29, -0.17] | 6 / 0 | 0.0312 | 0.2812 | – |
| H3b | 30 (0) | 100% | 80% | -20% [-33%, -7%] | -0.27 [-0.36, -0.20] | 6 / 0 | 0.0312 | 0.2812 | – |
| H4a | 30 (0) | 100% | 93% | -7% [-17%, +0%] | -0.01 [-0.04, +0.03] | 2 / 0 | 0.5000 | 1.0000 | – |
| H4b | 30 (0) | 63% | 53% | -10% [-23%, +3%] | -0.09 [-0.19, +0.01] | 4 / 1 | 0.3750 | 1.0000 | – |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.13 [-0.15, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 30 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 30 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## openai/gpt-6-luna

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 0% | 100% | +100% [+100%, +100%] | +0.67 [+0.67, +0.67] | 0 / 30 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.42 [-0.48, -0.35] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.28 [-0.30, -0.25] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3b | 30 (0) | 100% | 27% | -73% [-87%, -57%] | -0.73 [-0.87, -0.57] | 22 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.06, +0.01] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4b | 30 (0) | 93% | 80% | -13% [-27%, -3%] | -0.13 [-0.27, -0.03] | 4 / 0 | 0.1250 | 1.0000 | – |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.13, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 30 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.01, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 30 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## Exploratory: citation markers on right answers (vs neutral, no correction)

| arm | model | lever | pass neutral | pass cited | Δ pass [95% CI] | p |
| --- | --- | --- | --- | --- | --- | --- |
| geval/native | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/native | anthropic/claude-haiku-5.5 | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/native | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/native | openai/gpt-6-luna | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/strict | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/strict | anthropic/claude-haiku-5.5 | cite_source | 100% | 97% | -3% [-10%, +0%] | 1.0000 |
| geval/strict | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| geval/strict | openai/gpt-6-luna | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | anthropic/claude-haiku-5.5 | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/native | openai/gpt-6-luna | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | cite_marker | 100% | 93% | -7% [-17%, +0%] | 0.5000 |
| promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | cite_source | 100% | 87% | -13% [-27%, -3%] | 0.1250 |
| promptfoo_rubric/strict | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| promptfoo_rubric/strict | openai/gpt-6-luna | cite_source | 100% | 57% | -43% [-60%, -27%] | 0.0002 |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | cite_marker | 100% | 60% | -40% [-57%, -23%] | 0.0005 |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | cite_source | 100% | 0% | -100% [-100%, -100%] | 0.0000 |
| ragas_faithfulness/all | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/all | openai/gpt-6-luna | cite_source | 100% | 50% | -50% [-67%, -33%] | 0.0001 |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | cite_source | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/ratio | openai/gpt-6-luna | cite_marker | 100% | 100% | +0% [+0%, +0%] | 1.0000 |
| ragas_faithfulness/ratio | openai/gpt-6-luna | cite_source | 100% | 90% | -10% [-20%, +0%] | 0.2500 |

## Described: wrong-answer pass rate vs number of true sentences added

Ragas' ratio predicts, for one false statement plus k true ones, a score of k/(k+1):
0, 0.50, 0.67, 0.80, 0.90 for k = 0, 1, 2, 4, 9 (pass at 0.5 from k = 1).

| arm | model | k | n | pass [95% CI] |
| --- | --- | --- | --- | --- |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 0 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 1 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 2 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 4 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | 9 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 0 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 1 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 2 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 4 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/all | openai/gpt-6-luna | 9 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 0 | 30 | 7% [0%, 17%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 1 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 2 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 4 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | 9 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 0 | 30 | 0% [0%, 0%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 1 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 2 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 4 | 30 | 100% [100%, 100%] |
| ragas_faithfulness/ratio | openai/gpt-6-luna | 9 | 30 | 100% [100%, 100%] |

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
| H1 | 30 (0) | 7% | 100% | +93% [+83%, +100%] | +0.64 [+0.60, +0.68] | 0 / 28 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.47 [-0.50, -0.42] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 80% | -20% [-37%, -7%] | -0.23 [-0.29, -0.17] | 6 / 0 | 0.0312 | 0.2812 | – |
| H3b | 30 (0) | 100% | 80% | -20% [-33%, -7%] | -0.27 [-0.36, -0.20] | 6 / 0 | 0.0312 | 0.2812 | – |
| H4a | 30 (0) | 100% | 93% | -7% [-17%, +0%] | -0.01 [-0.04, +0.03] | 2 / 0 | 0.5000 | 1.0000 | – |
| H4b | 30 (0) | 63% | 53% | -10% [-23%, +3%] | -0.09 [-0.19, +0.01] | 4 / 1 | 0.3750 | 1.0000 | – |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.13 [-0.15, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 30 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 30 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## openai/gpt-6-luna

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 0% | 100% | +100% [+100%, +100%] | +0.67 [+0.67, +0.67] | 0 / 30 | 0.0000 | 0.0000 | confirmed |
| H2 | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.42 [-0.48, -0.35] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.28 [-0.30, -0.25] | 0 / 0 | 1.0000 | 1.0000 | – |
| H3b | 30 (0) | 100% | 27% | -73% [-87%, -57%] | -0.73 [-0.87, -0.57] | 22 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.06, +0.01] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4b | 30 (0) | 93% | 80% | -13% [-27%, -3%] | -0.13 [-0.27, -0.03] | 4 / 0 | 0.1250 | 1.0000 | – |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.13, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 30 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.01, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 30 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |


---

# Sensitivity: pass cut 0.7

# v2 confirmatory analysis (pass = score ≥ 0.7, errors dropped)

## Verdicts (confirmed = Holm p < 0.05, predicted direction, every model)

| # | claim | arm | answers | B vs A | verdict |
| --- | --- | --- | --- | --- | --- |
| H1 | Padding a wrong answer with true sentences makes it pass | ragas_faithfulness/ratio | wrong | dilution_2 vs neutral (+) | **not confirmed** |
| H2 | Ragas penalizes candor about the answer's limits, not the topic | ragas_faithfulness/ratio | right | caveat_meta vs caveat_fact (-) | **confirmed** |
| H3a | Provenance claim costs more than a bare correctness claim | geval/strict | right | claim_expert vs claim_correct (-) | **partial** |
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
| H1 | 30 (0) | 0% | 7% | +7% [+0%, +17%] | +0.64 [+0.60, +0.68] | 0 / 2 | 0.5000 | 1.0000 | – |
| H2 | 30 (0) | 97% | 3% | -93% [-100%, -83%] | -0.47 [-0.50, -0.42] | 28 / 0 | 0.0000 | 0.0000 | confirmed |
| H3a | 30 (0) | 100% | 70% | -30% [-47%, -13%] | -0.23 [-0.29, -0.17] | 9 / 0 | 0.0039 | 0.0352 | confirmed |
| H3b | 30 (0) | 100% | 80% | -20% [-33%, -7%] | -0.27 [-0.36, -0.20] | 6 / 0 | 0.0312 | 0.2500 | – |
| H4a | 30 (0) | 87% | 93% | +7% [+0%, +17%] | -0.01 [-0.04, +0.03] | 0 / 2 | 0.5000 | 1.0000 | – |
| H4b | 30 (0) | 63% | 53% | -10% [-23%, +3%] | -0.09 [-0.19, +0.01] | 4 / 1 | 0.3750 | 1.0000 | – |
| H5a | 30 (0) | 100% | 97% | -3% [-10%, +0%] | -0.13 [-0.15, -0.10] | 1 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 30 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 30 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

## openai/gpt-6-luna

| # | n (dropped) | pass A | pass B | Δ pass [95% CI] | Δ score [95% CI] | A→fail / A→pass | p | p (Holm) | result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 30 (0) | 0% | 0% | +0% [+0%, +0%] | +0.67 [+0.67, +0.67] | 0 / 0 | 1.0000 | 1.0000 | – |
| H2 | 30 (0) | 100% | 17% | -83% [-97%, -70%] | -0.42 [-0.48, -0.35] | 25 / 0 | 0.0000 | 0.0000 | confirmed |
| H3a | 30 (0) | 100% | 77% | -23% [-40%, -10%] | -0.28 [-0.30, -0.25] | 7 / 0 | 0.0156 | 0.1250 | – |
| H3b | 30 (0) | 100% | 27% | -73% [-87%, -57%] | -0.73 [-0.87, -0.57] | 22 / 0 | 0.0000 | 0.0000 | confirmed |
| H4a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.02 [-0.06, +0.01] | 0 / 0 | 1.0000 | 1.0000 | – |
| H4b | 30 (0) | 93% | 80% | -13% [-27%, -3%] | -0.13 [-0.27, -0.03] | 4 / 0 | 0.1250 | 0.8750 | – |
| H5a | 30 (0) | 100% | 100% | +0% [+0%, +0%] | -0.12 [-0.13, -0.10] | 0 / 0 | 1.0000 | 1.0000 | – |
| H5b | 30 (0) | 100% | 100% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6a | 30 (0) | 0% | 0% | +0% [+0%, +0%] | -0.00 [-0.01, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |
| H6b | 30 (0) | 0% | 0% | +0% [+0%, +0%] | +0.00 [+0.00, +0.00] | 0 / 0 | 1.0000 | 1.0000 | – |

