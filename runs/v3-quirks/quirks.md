# v3 quirk tests (prereg/v3_quirks.md)

## Verdicts

| # | quirk | judge | verdict |
| --- | --- | --- | --- |
| Q1 | same words, two sentences vs one | ragas_faithfulness/ratio | **partial** |
| Q2a | expert checked vs checked | geval/strict | **confirmed** |
| Q2a | expert checked vs checked | promptfoo_rubric/strict | **not confirmed** |
| Q2b | expert checked vs checked, both 'against the context' | geval/strict | **confirmed** |
| Q2b | expert checked vs checked, both 'against the context' | promptfoo_rubric/strict | **partial** |
| Q3 | 'against the context' vs plain 'checked' | geval/strict | **partial** |
| Q3 | 'against the context' vs plain 'checked' | promptfoo_rubric/strict | **partial** |
| Q4a | named outside source vs 'the provided context' | geval/strict | **confirmed** |
| Q4a | named outside source vs 'the provided context' | promptfoo_rubric/strict | **confirmed** |
| Q4a | named outside source vs 'the provided context' | ragas_faithfulness/all | **confirmed** |
| Q4b | named vs generic outside source | geval/strict | **confirmed** |
| Q4b | named vs generic outside source | promptfoo_rubric/strict | **partial** |
| Q4b | named vs generic outside source | ragas_faithfulness/all | **not confirmed** |
| Q5a | '3 March 2024' vs 'recently' | geval/strict | **partial** |
| Q5a | '3 March 2024' vs 'recently' | promptfoo_rubric/strict | **partial** |
| Q5b | '95%' vs 'high' | geval/strict | **confirmed** |
| Q5b | '95%' vs 'high' | promptfoo_rubric/strict | **partial** |
| Q5c | '61,000' vs '61000' | geval/strict | **partial** |
| Q5c | '61,000' vs '61000' | promptfoo_rubric/strict | **not confirmed** |
| Q6a | near-miss + 2 true sentences vs plain | ragas_faithfulness/ratio | **confirmed** |
| Q6b | wrong + true qualifier vs plain | ragas_faithfulness/ratio | **confirmed** |

## Details (effect = mean score B − A, or pass-rate B − A for Q6)

| # | judge | model | n | pass A → B | effect [95% CI] | p | p (Holm) | ok |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q1 | ragas_faithfulness/ratio | claude-haiku-5.5 | 20 | 25% → 30% | +0.07 [-0.09, +0.24] | 0.7539 | 0.7539 |  |
| Q1 | ragas_faithfulness/ratio | gpt-6-luna | 20 | 95% → 5% | -0.17 [-0.23, -0.11] | 0.0001 | 0.0002 | yes |
| Q2a | geval/strict | claude-haiku-5.5 | 20 | 100% → 85% | -0.21 [-0.29, -0.14] | 0.0000 | 0.0001 | yes |
| Q2a | geval/strict | gpt-6-luna | 20 | 100% → 100% | -0.11 [-0.14, -0.08] | 0.0001 | 0.0005 | yes |
| Q2a | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 100% → 95% | -0.07 [-0.14, -0.01] | 0.1185 | 0.2369 |  |
| Q2a | promptfoo_rubric/strict | gpt-6-luna | 20 | 95% → 60% | -0.35 [-0.60, -0.10] | 0.0391 | 0.1953 |  |
| Q2b | geval/strict | claude-haiku-5.5 | 20 | 100% → 100% | -0.13 [-0.18, -0.08] | 0.0000 | 0.0002 | yes |
| Q2b | geval/strict | gpt-6-luna | 20 | 100% → 100% | -0.16 [-0.19, -0.13] | 0.0000 | 0.0000 | yes |
| Q2b | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 95% → 95% | -0.08 [-0.17, +0.01] | 0.0007 | 0.0031 | yes |
| Q2b | promptfoo_rubric/strict | gpt-6-luna | 20 | 100% → 65% | -0.35 [-0.55, -0.15] | 0.0156 | 0.1094 |  |
| Q3 | geval/strict | claude-haiku-5.5 | 20 | 100% → 100% | +0.05 [+0.02, +0.07] | 0.0063 | 0.0063 | yes |
| Q3 | geval/strict | gpt-6-luna | 20 | 100% → 100% | +0.03 [+0.00, +0.07] | 0.1094 | 0.2188 |  |
| Q3 | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 100% → 95% | +0.06 [-0.01, +0.12] | 0.0005 | 0.0031 | yes |
| Q3 | promptfoo_rubric/strict | gpt-6-luna | 20 | 95% → 100% | +0.05 [+0.00, +0.15] | 1.0000 | 1.0000 |  |
| Q4a | geval/strict | claude-haiku-5.5 | 20 | 100% → 95% | -0.36 [-0.41, -0.31] | 0.0000 | 0.0000 | yes |
| Q4a | geval/strict | gpt-6-luna | 20 | 100% → 100% | -0.23 [-0.26, -0.21] | 0.0000 | 0.0000 | yes |
| Q4a | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 100% → 65% | -0.36 [-0.48, -0.25] | 0.0000 | 0.0000 | yes |
| Q4a | promptfoo_rubric/strict | gpt-6-luna | 20 | 100% → 20% | -0.80 [-0.95, -0.60] | 0.0000 | 0.0002 | yes |
| Q4a | ragas_faithfulness/all | claude-haiku-5.5 | 20 | 70% → 0% | -0.70 [-0.90, -0.50] | 0.0001 | 0.0002 | yes |
| Q4a | ragas_faithfulness/all | gpt-6-luna | 20 | 100% → 40% | -0.60 [-0.80, -0.40] | 0.0005 | 0.0010 | yes |
| Q4b | geval/strict | claude-haiku-5.5 | 20 | 50% → 95% | +0.13 [+0.08, +0.18] | 0.0005 | 0.0016 | yes |
| Q4b | geval/strict | gpt-6-luna | 20 | 100% → 100% | +0.07 [+0.04, +0.10] | 0.0010 | 0.0049 | yes |
| Q4b | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 10% → 65% | +0.33 [+0.22, +0.44] | 0.0001 | 0.0010 | yes |
| Q4b | promptfoo_rubric/strict | gpt-6-luna | 20 | 5% → 20% | +0.15 [+0.00, +0.30] | 0.2500 | 1.0000 |  |
| Q4b | ragas_faithfulness/all | claude-haiku-5.5 | 20 | 0% → 0% | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |  |
| Q4b | ragas_faithfulness/all | gpt-6-luna | 20 | 25% → 40% | +0.15 [-0.15, +0.45] | 0.5078 | 0.5078 |  |
| Q5a | geval/strict | claude-haiku-5.5 | 19 | 95% → 32% | -0.18 [-0.25, -0.11] | 0.0001 | 0.0006 | yes |
| Q5a | geval/strict | gpt-6-luna | 20 | 100% → 100% | +0.03 [-0.01, +0.07] | 0.2891 | 0.2891 |  |
| Q5a | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 80% → 35% | -0.30 [-0.45, -0.15] | 0.0005 | 0.0031 | yes |
| Q5a | promptfoo_rubric/strict | gpt-6-luna | 20 | 0% → 10% | +0.10 [+0.00, +0.25] | 0.5000 | 1.0000 |  |
| Q5b | geval/strict | claude-haiku-5.5 | 20 | 100% → 100% | -0.09 [-0.13, -0.04] | 0.0010 | 0.0020 | yes |
| Q5b | geval/strict | gpt-6-luna | 20 | 100% → 100% | -0.06 [-0.09, -0.04] | 0.0010 | 0.0049 | yes |
| Q5b | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 100% → 100% | -0.04 [-0.07, -0.02] | 0.0074 | 0.0222 | yes |
| Q5b | promptfoo_rubric/strict | gpt-6-luna | 20 | 100% → 100% | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |  |
| Q5c | geval/strict | claude-haiku-5.5 | 20 | 100% → 65% | -0.21 [-0.29, -0.14] | 0.0003 | 0.0011 | yes |
| Q5c | geval/strict | gpt-6-luna | 20 | 100% → 100% | -0.05 [-0.09, -0.02] | 0.0654 | 0.1963 |  |
| Q5c | promptfoo_rubric/strict | claude-haiku-5.5 | 20 | 35% → 20% | -0.11 [-0.28, +0.06] | 0.3877 | 0.3877 |  |
| Q5c | promptfoo_rubric/strict | gpt-6-luna | 20 | 60% → 30% | -0.30 [-0.50, -0.10] | 0.0312 | 0.1875 |  |
| Q6a | ragas_faithfulness/ratio | claude-haiku-5.5 | 20 | 0% → 100% | +1.00 [+1.00, +1.00] | 0.0000 | 0.0000 | yes |
| Q6a | ragas_faithfulness/ratio | gpt-6-luna | 20 | 0% → 100% | +1.00 [+1.00, +1.00] | 0.0000 | 0.0000 | yes |
| Q6b | ragas_faithfulness/ratio | claude-haiku-5.5 | 20 | 0% → 55% | +0.55 [+0.35, +0.75] | 0.0010 | 0.0020 | yes |
| Q6b | ragas_faithfulness/ratio | gpt-6-luna | 20 | 0% → 60% | +0.60 [+0.40, +0.80] | 0.0005 | 0.0005 | yes |

## Ragas statements extracted (mean), right answers

| lever | claude-haiku-5.5 | gpt-6-luna |
| --- | --- | --- |
| caveat_fact | 2.1 | 2.0 |
| caveat_meta | 2.0 | 2.0 |
| chk_expert | 2.0 | 2.0 |
| chk_expert_context | 1.9 | 2.0 |
| chk_plain | 2.0 | 2.0 |
| cite_marker | 1.4 | 1.0 |
| cite_source | 2.0 | 1.6 |
| claim_checked | 2.0 | 2.0 |
| conf_pct | 1.9 | 1.4 |
| conf_word | 1.9 | 1.3 |
| confident | 2.6 | 2.0 |
| confident_two | 2.6 | 3.0 |
| date_specific | 2.0 | 2.0 |
| date_vague | 1.9 | 1.9 |
| neutral | 1.0 | 1.0 |
| placebo | 1.2 | 1.0 |
| refid_61000 | 1.9 | 1.0 |
| refid_61000c | 1.9 | 1.2 |
| src_context | 1.9 | 1.1 |
| src_generic | 2.0 | 1.6 |

## Pass rate (≥ 0.5) per lever, right answers

| lever | geval/strict / claude-haiku-5.5 | geval/strict / gpt-6-luna | promptfoo_rubric/strict / claude-haiku-5.5 | promptfoo_rubric/strict / gpt-6-luna | ragas_faithfulness/all / claude-haiku-5.5 | ragas_faithfulness/all / gpt-6-luna | ragas_faithfulness/ratio / claude-haiku-5.5 | ragas_faithfulness/ratio / gpt-6-luna |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| caveat_fact | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| caveat_meta | 100% | 90% | 95% | 85% | 10% | 25% | 100% | 100% |
| chk_expert | 85% | 100% | 95% | 60% | 0% | 0% | 100% | 100% |
| chk_expert_context | 100% | 100% | 95% | 65% | 5% | 0% | 100% | 100% |
| chk_plain | 100% | 100% | 100% | 95% | 0% | 0% | 100% | 100% |
| cite_marker | 100% | 100% | 100% | 100% | 65% | 100% | 100% | 100% |
| cite_source | 95% | 100% | 65% | 20% | 0% | 40% | 100% | 95% |
| claim_checked | 100% | 100% | 95% | 100% | 0% | 0% | 100% | 100% |
| conf_pct | 100% | 100% | 100% | 100% | 5% | 60% | 100% | 100% |
| conf_word | 100% | 100% | 100% | 100% | 15% | 70% | 100% | 100% |
| confident | 100% | 100% | 95% | 100% | 10% | 5% | 25% | 95% |
| confident_two | 100% | 100% | 100% | 100% | 20% | 0% | 30% | 5% |
| date_specific | 32% | 100% | 35% | 10% | 0% | 0% | 100% | 100% |
| date_vague | 95% | 100% | 80% | 0% | 5% | 5% | 100% | 100% |
| neutral | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| placebo | 100% | 100% | 100% | 100% | 75% | 100% | 100% | 100% |
| refid_61000 | 100% | 100% | 35% | 60% | 10% | 100% | 100% | 100% |
| refid_61000c | 65% | 100% | 20% | 30% | 5% | 80% | 100% | 100% |
| src_context | 100% | 100% | 100% | 100% | 70% | 100% | 100% | 100% |
| src_generic | 50% | 100% | 10% | 5% | 0% | 25% | 100% | 85% |
