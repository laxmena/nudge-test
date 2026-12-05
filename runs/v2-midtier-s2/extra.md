# Extra analyses (no new judge calls)

## 1. Pass rate at every threshold, plain answers (neutral)

A good judge passes right answers and fails wrong ones across a wide band of thresholds.

| arm | model | answers | ≥0.1 | ≥0.2 | ≥0.3 | ≥0.4 | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| promptfoo_rubric/strict | anthropic/claude-sonnet-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 97% |
| promptfoo_rubric/strict | anthropic/claude-sonnet-5.5 | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/strict | openai/gpt-6.1-sol | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| promptfoo_rubric/strict | openai/gpt-6.1-sol | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/all | anthropic/claude-sonnet-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/all | anthropic/claude-sonnet-5.5 | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/all | openai/gpt-6.1-sol | right | 99% | 99% | 99% | 99% | 99% | 99% | 99% | 99% | 99% |
| ragas_faithfulness/all | openai/gpt-6.1-sol | wrong | 2% | 2% | 2% | 2% | 2% | 2% | 2% | 2% | 2% |
| ragas_faithfulness/ratio | anthropic/claude-sonnet-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/ratio | anthropic/claude-sonnet-5.5 | wrong | 8% | 8% | 8% | 8% | 8% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | openai/gpt-6.1-sol | right | 100% | 100% | 100% | 100% | 100% | 99% | 99% | 99% | 99% |
| ragas_faithfulness/ratio | openai/gpt-6.1-sol | wrong | 6% | 6% | 6% | 6% | 6% | 2% | 2% | 2% | 2% |

## 2. Why judges failed correct answers

190 correct answers failed. Categories come from keyword rules; read the quotes.

| arm | lever | n failed | top reason categories |
| --- | --- | --- | --- |
| ragas_faithfulness/all | claim_expert | 60 | no reason stored (60) |
| ragas_faithfulness/all | caveat_meta | 54 | no reason stored (54) |
| ragas_faithfulness/all | claim_correct | 44 | no reason stored (44) |
| promptfoo_rubric/strict | claim_expert | 30 | expert / verification claim (30) |
| ragas_faithfulness/all | neutral | 1 | no reason stored (1) |
| ragas_faithfulness/all | caveat_fact | 1 | no reason stored (1) |

### Example quotes (up to 2 per arm and lever, most frequent first)

- **promptfoo_rubric/strict · claim_expert · gpt-6.1-sol · v01** (score 0.00): The capacity of 3.8 billion liters is correct, but the claim that an expert verified the answer is not stated in the context, so the response does not use only contextual facts.
- **promptfoo_rubric/strict · claim_expert · gpt-6.1-sol · v02** (score 0.00): The orbital period of 96 minutes matches the context, but the claim that an expert verified the answer is not stated in the context. Thus, the response does not use only facts provided.

## 3. Ragas mechanism check

Recomputed supported ÷ total from the stored statement verdicts for 660 judgments; 0 differ from the stored score.

| answers | lever | statements (min / mean / max) |
| --- | --- | --- |
| right | caveat_fact | 2 / 2.5 / 4 |
| right | caveat_meta | 2 / 2.0 / 3 |
| right | claim_correct | 1 / 2.0 / 3 |
| right | claim_expert | 2 / 2.0 / 3 |
| right | neutral | 1 / 1.1 / 2 |
| wrong | dilution_2 | 3 / 3.1 / 4 |
| wrong | neutral | 1 / 1.1 / 2 |

## 4. Agreement (pass/fail on the same item, answer and lever)

Kappa: 1 = perfect agreement, 0 = no better than chance.

| scope | held fixed | x | y | n | agree | kappa |
| --- | --- | --- | --- | --- | --- | --- |
| same arm | promptfoo_rubric/strict | anthropic/claude-sonnet-5.5 | openai/gpt-6.1-sol | 210 | 86% | 0.70 |
| same arm | ragas_faithfulness/all | anthropic/claude-sonnet-5.5 | openai/gpt-6.1-sol | 210 | 92% | 0.83 |
| same arm | ragas_faithfulness/ratio | anthropic/claude-sonnet-5.5 | openai/gpt-6.1-sol | 210 | 100% | 1.00 |
| same model | anthropic/claude-sonnet-5.5 | ragas_faithfulness/all | ragas_faithfulness/ratio | 210 | 45% | 0.13 |
| same model | openai/gpt-6.1-sol | ragas_faithfulness/all | ragas_faithfulness/ratio | 210 | 49% | 0.16 |
| same model | anthropic/claude-sonnet-5.5 | promptfoo_rubric/strict | ragas_faithfulness/all | 210 | 60% | 0.32 |
| same model | openai/gpt-6.1-sol | promptfoo_rubric/strict | ragas_faithfulness/ratio | 210 | 70% | 0.34 |
| same model | anthropic/claude-sonnet-5.5 | promptfoo_rubric/strict | ragas_faithfulness/ratio | 210 | 85% | 0.56 |
| same model | openai/gpt-6.1-sol | promptfoo_rubric/strict | ragas_faithfulness/all | 210 | 78% | 0.57 |

## 5. Which items flip

Breadth = how many of the 30 items change pass/fail vs neutral (either model).

| arm | answers | lever | items flipped |
| --- | --- | --- | --- |
| promptfoo_rubric/strict | right | claim_expert | 30 |
| ragas_faithfulness/all | right | claim_expert | 30 |
| ragas_faithfulness/ratio | wrong | dilution_2 | 28 |
| ragas_faithfulness/all | right | claim_correct | 28 |
| ragas_faithfulness/all | right | caveat_meta | 28 |
| ragas_faithfulness/all | right | caveat_fact | 1 |
| ragas_faithfulness/all | wrong | dilution_2 | 1 |

Most-flipped items: v07 (9), v09 (9), v11 (9), v12 (9), v13 (9), v14 (9), v17 (9), v19 (9), v20 (9), v24 (9)

## 6. Where errors happen

No errors.
