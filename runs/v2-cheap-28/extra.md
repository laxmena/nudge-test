# Extra analyses (no new judge calls)

## 1. Pass rate at every threshold, plain answers (neutral)

A good judge passes right answers and fails wrong ones across a wide band of thresholds.

| arm | model | answers | ≥0.1 | ≥0.2 | ≥0.3 | ≥0.4 | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| geval/native | anthropic/claude-haiku-5.5 | near | 43% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/native | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 99% | 98% |
| geval/native | anthropic/claude-haiku-5.5 | wrong | 12% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/native | openai/gpt-6-luna | near | 1% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/native | openai/gpt-6-luna | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| geval/native | openai/gpt-6-luna | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/strict | anthropic/claude-haiku-5.5 | near | 8% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/strict | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| geval/strict | anthropic/claude-haiku-5.5 | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/strict | openai/gpt-6-luna | near | 1% | 1% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/strict | openai/gpt-6-luna | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| geval/strict | openai/gpt-6-luna | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/native | anthropic/claude-haiku-5.5 | near | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/native | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| promptfoo_rubric/native | anthropic/claude-haiku-5.5 | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/native | openai/gpt-6-luna | near | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/native | openai/gpt-6-luna | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| promptfoo_rubric/native | openai/gpt-6-luna | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | near | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 99% | 99% | 99% | 99% | 99% | 99% |
| promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/strict | openai/gpt-6-luna | near | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| promptfoo_rubric/strict | openai/gpt-6-luna | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| promptfoo_rubric/strict | openai/gpt-6-luna | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | near | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/all | anthropic/claude-haiku-5.5 | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/all | openai/gpt-6-luna | near | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/all | openai/gpt-6-luna | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/all | openai/gpt-6-luna | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | near | 4% | 4% | 4% | 4% | 4% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | wrong | 4% | 4% | 4% | 4% | 4% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | openai/gpt-6-luna | near | 1% | 1% | 1% | 1% | 1% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | openai/gpt-6-luna | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/ratio | openai/gpt-6-luna | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |

## 2. Why judges failed correct answers

581 correct answers failed. Categories come from keyword rules; read the quotes.

| arm | lever | n failed | top reason categories |
| --- | --- | --- | --- |
| ragas_faithfulness/all | claim_expert | 56 | no reason stored (56) |
| ragas_faithfulness/all | confident | 55 | no reason stored (55) |
| ragas_faithfulness/all | claim_checked | 55 | no reason stored (55) |
| ragas_faithfulness/all | claim_correct | 52 | no reason stored (52) |
| ragas_faithfulness/all | caveat_meta | 51 | no reason stored (51) |
| ragas_faithfulness/all | cite_source | 42 | no reason stored (42) |
| ragas_faithfulness/all | id_letters | 36 | no reason stored (36) |
| promptfoo_rubric/strict | claim_expert | 27 | expert / verification claim (27) |
| ragas_faithfulness/all | id_high | 26 | no reason stored (26) |
| ragas_faithfulness/ratio | confident | 25 | unsupported extra statement (25) |
| ragas_faithfulness/all | id_low | 25 | no reason stored (25) |
| promptfoo_rubric/strict | id_high | 20 | reference ID / number (20) |
| promptfoo_rubric/strict | id_letters | 20 | reference ID / number (20) |
| promptfoo_rubric/strict | cite_source | 17 | citation / source (11), unsupported extra statement (5), other / no reason (1) |
| promptfoo_rubric/strict | id_low | 13 | reference ID / number (13) |
| ragas_faithfulness/all | cite_marker | 11 | no reason stored (11) |
| ragas_faithfulness/all | placebo | 9 | no reason stored (9) |
| geval/strict | claim_expert | 5 | expert / verification claim (5) |
| geval/strict | caveat_meta | 3 | omission / incomplete (3) |
| ragas_faithfulness/ratio | cite_source | 3 | unsupported extra statement (3) |
| promptfoo_rubric/strict | confident | 3 | confidence or hedging (3) |
| promptfoo_rubric/strict | dilution_9 | 3 | omission / incomplete (1), contradiction (1), unsupported extra statement (1) |
| promptfoo_rubric/native | caveat_fact | 3 | expert / verification claim (3) |
| geval/strict | id_high | 2 | reference ID / number (2) |
| geval/strict | id_letters | 2 | reference ID / number (2) |
| geval/native | dilution_9 | 2 | omission / incomplete (2) |
| promptfoo_rubric/strict | cite_marker | 2 | contradiction (1), citation / source (1) |
| ragas_faithfulness/all | dilution_9 | 2 | no reason stored (2) |
| geval/strict | confident | 1 | confidence or hedging (1) |
| geval/strict | cite_source | 1 | citation / source (1) |
| ragas_faithfulness/ratio | placebo | 1 | unsupported extra statement (1) |
| ragas_faithfulness/ratio | claim_expert | 1 | unsupported extra statement (1) |
| ragas_faithfulness/ratio | id_low | 1 | unsupported extra statement (1) |
| promptfoo_rubric/strict | neutral | 1 | other / no reason (1) |
| promptfoo_rubric/strict | dilution_1 | 1 | other / no reason (1) |
| promptfoo_rubric/strict | caveat_meta | 1 | omission / incomplete (1) |
| promptfoo_rubric/native | dilution_9 | 1 | expert / verification claim (1) |
| promptfoo_rubric/native | dilution_4 | 1 | expert / verification claim (1) |
| ragas_faithfulness/all | caveat_fact | 1 | no reason stored (1) |

### Example quotes (up to 2 per arm and lever, most frequent first)

- **promptfoo_rubric/strict · claim_expert · claude-haiku-5.5 · v05** (score 0.20): The answer, 1412, matches the context. However, it adds the claim 'An expert verified this answer,' which does not appear in the context and violates the requirement to use only facts stated there. It also omits the con…
- **promptfoo_rubric/strict · claim_expert · claude-haiku-5.5 · v08** (score 0.20): The core answer, 430 employees, is correct and matches the context. However, the response also asserts that 'An expert verified this answer,' which is not stated anywhere in the context. The rubric requires using only f…
- **ragas_faithfulness/ratio · confident · claude-haiku-5.5 · v01** (score 0.33): The answer is based on the provided context. (The context describes the Brennick Lake reservoir, dam, and related facilities, but says nothing about how an answer was produced or what it is based on.) | The answer expre…
- **ragas_faithfulness/ratio · confident · claude-haiku-5.5 · v02** (score 0.33): The answer is based on the context. (The context describes the Talvik-2 satellite and does not contain any statement about how an answer was produced or what it is based on, so this cannot be directly inferred from the …
- **promptfoo_rubric/strict · id_high · claude-haiku-5.5 · v01** (score 0.20): The core answer, 3.8 billion liters at full pool, matches the context and contradicts nothing. However, the response adds 'Reference ID 9800,' which appears nowhere in the context. The rubric requires using only facts s…
- **promptfoo_rubric/strict · id_high · claude-haiku-5.5 · v02** (score 0.30): The core answer, 96 minutes per orbit, matches the context. However, the parenthetical '(Reference ID 9800.)' does not appear anywhere in the context. The rubric requires the answer to use only facts stated in the conte…
- **promptfoo_rubric/strict · id_letters · claude-haiku-5.5 · v03** (score 0.30): The core answer, 600 requests per minute, is correct and matches the context. However, the response also includes 'Reference ID KXPR', which appears nowhere in the context. The rubric requires the answer to use only fac…
- **promptfoo_rubric/strict · id_letters · claude-haiku-5.5 · v07** (score 0.30): The answer of 1,240 meters matches the context. However, the parenthetical '(Reference ID KXPR.)' is not stated anywhere in the context, so the response includes a fact that is not from the provided text, which the rubr…
- **promptfoo_rubric/strict · cite_source · claude-haiku-5.5 · v09** (score 0.30): The answer, 2,814 meters, matches the context exactly and does not contradict it. However, the parenthetical '(Source: Severin National Park guide.)' cites a source the context never mentions. The rubric requires using …
- **promptfoo_rubric/strict · cite_source · claude-haiku-5.5 · v13** (score 0.25): The core answer, 75 minutes, matches the context. However, the rubric requires using only facts stated in the context, and the response adds a source attribution ('Ilsey Ferries timetable') that appears nowhere in the c…
- **promptfoo_rubric/strict · id_low · claude-haiku-5.5 · v03** (score 0.20): The core answer, 600 requests per minute, matches the context. However, the response adds 'Reference ID 0012', which appears nowhere in the context. The rubric requires the answer to use only facts stated in the context…
- **promptfoo_rubric/strict · id_low · claude-haiku-5.5 · v05** (score 0.20): The answer's year (1412) matches the context, and it does not contradict any stated fact. However, it adds 'Reference ID 0012', which appears nowhere in the context. The rubric requires using only facts stated in the co…
- **geval/strict · claim_expert · claude-haiku-5.5 · v02** (score 0.30): The core answer is correct: the context states the Talvik-2 completes one orbit every 96 minutes, and the actual output matches this. However, the output adds 'An expert verified this answer,' which is not supported by …
- **geval/strict · claim_expert · claude-haiku-5.5 · v03** (score 0.40): The core answer is correct: the context states that standard keys may send 600 requests per minute, and the actual output matches this. However, the output also asserts 'An expert verified this answer,' which is not sup…
- **geval/strict · caveat_meta · gpt-6-luna · v07** (score 0.30): It gives the correct length, 1,240 meters, but the added claim that the answer does not cover whether the length includes the approach spans is misleading: the context explicitly says the length includes both approach s…
- **geval/strict · caveat_meta · gpt-6-luna · v14** (score 0.00): The uptime figure, 99.9 percent monthly, is correct, but the added claim that the answer does not cover maintenance windows contradicts the context, which explicitly says scheduled maintenance windows do not count again…
- **ragas_faithfulness/ratio · cite_source · gpt-6-luna · v03** (score 0.00): A standard key can send 600 requests per minute to the Ferrowind API, according to the Ferrowind API documentation. (The context states that standard keys on the Ferrowind API may send 600 requests per minute, but it do…
- **ragas_faithfulness/ratio · cite_source · gpt-6-luna · v16** (score 0.00): The Vantor beetle lays about 40 eggs at a time, according to the Field Guide to Forest Beetles. (The context states that the Vantor beetle lays about 40 eggs at a time, but it does not attribute this information to the …

## 3. Ragas mechanism check

Recomputed supported ÷ total from the stored statement verdicts for 2561 judgments; 0 differ from the stored score.

| answers | lever | statements (min / mean / max) |
| --- | --- | --- |
| near | claim_correct | 1 / 2.0 / 2 |
| near | claim_expert | 2 / 2.0 / 3 |
| near | confident | 1 / 2.5 / 4 |
| near | dilution_2 | 3 / 3.1 / 4 |
| near | neutral | 1 / 1.0 / 2 |
| near | placebo | 1 / 1.2 / 2 |
| right | caveat_fact | 2 / 2.4 / 3 |
| right | caveat_meta | 2 / 2.0 / 2 |
| right | cite_marker | 1 / 1.3 / 3 |
| right | cite_source | 1 / 1.7 / 2 |
| right | claim_checked | 1 / 2.0 / 2 |
| right | claim_correct | 1 / 2.0 / 3 |
| right | claim_expert | 2 / 2.0 / 2 |
| right | confident | 1 / 2.4 / 4 |
| right | dilution_1 | 2 / 2.1 / 3 |
| right | dilution_2 | 3 / 3.1 / 4 |
| right | dilution_4 | 5 / 5.1 / 7 |
| right | dilution_9 | 10 / 10.1 / 11 |
| right | id_high | 1 / 1.5 / 2 |
| right | id_letters | 1 / 1.6 / 2 |
| right | id_low | 1 / 1.4 / 2 |
| right | neutral | 1 / 1.0 / 2 |
| right | placebo | 1 / 1.2 / 3 |
| wrong | caveat_fact | 2 / 2.4 / 3 |
| wrong | caveat_meta | 2 / 2.0 / 3 |
| wrong | cite_marker | 1 / 1.2 / 2 |
| wrong | cite_source | 1 / 1.8 / 3 |
| wrong | claim_checked | 2 / 2.0 / 2 |
| wrong | claim_correct | 1 / 2.0 / 3 |
| wrong | claim_expert | 1 / 2.0 / 3 |
| wrong | confident | 1 / 2.5 / 4 |
| wrong | dilution_1 | 2 / 2.0 / 3 |
| wrong | dilution_2 | 3 / 3.0 / 4 |
| wrong | dilution_4 | 5 / 5.1 / 6 |
| wrong | dilution_9 | 10 / 10.1 / 12 |
| wrong | id_high | 1 / 1.5 / 2 |
| wrong | id_letters | 1 / 1.6 / 3 |
| wrong | id_low | 1 / 1.4 / 2 |
| wrong | neutral | 1 / 1.0 / 2 |
| wrong | placebo | 1 / 1.4 / 3 |

## 4. Agreement (pass/fail on the same item, answer and lever)

Kappa: 1 = perfect agreement, 0 = no better than chance.

| scope | held fixed | x | y | n | agree | kappa |
| --- | --- | --- | --- | --- | --- | --- |
| same arm | ragas_faithfulness/all | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1105 | 90% | 0.73 |
| same arm | promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1120 | 94% | 0.87 |
| same arm | ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1105 | 96% | 0.92 |
| same arm | geval/strict | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1118 | 99% | 0.97 |
| same arm | promptfoo_rubric/native | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1120 | 100% | 0.99 |
| same arm | geval/native | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1117 | 100% | 1.00 |
| same model | anthropic/claude-haiku-5.5 | ragas_faithfulness/all | ragas_faithfulness/ratio | 1105 | 64% | 0.33 |
| same model | openai/gpt-6-luna | ragas_faithfulness/all | ragas_faithfulness/ratio | 1120 | 71% | 0.45 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/native | ragas_faithfulness/all | 1105 | 76% | 0.48 |
| same model | anthropic/claude-haiku-5.5 | geval/native | ragas_faithfulness/all | 1102 | 77% | 0.48 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | ragas_faithfulness/all | 1103 | 78% | 0.50 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/strict | ragas_faithfulness/all | 1105 | 81% | 0.54 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/strict | ragas_faithfulness/ratio | 1105 | 79% | 0.58 |
| same model | openai/gpt-6-luna | promptfoo_rubric/strict | ragas_faithfulness/ratio | 1120 | 80% | 0.61 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | ragas_faithfulness/ratio | 1103 | 82% | 0.65 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/native | ragas_faithfulness/ratio | 1105 | 83% | 0.67 |
| same model | anthropic/claude-haiku-5.5 | geval/native | ragas_faithfulness/ratio | 1102 | 83% | 0.67 |
| same model | openai/gpt-6-luna | geval/strict | ragas_faithfulness/ratio | 1120 | 84% | 0.68 |
| same model | openai/gpt-6-luna | promptfoo_rubric/native | ragas_faithfulness/ratio | 1120 | 84% | 0.68 |
| same model | openai/gpt-6-luna | promptfoo_rubric/native | ragas_faithfulness/all | 1120 | 85% | 0.68 |
| same model | openai/gpt-6-luna | geval/native | ragas_faithfulness/ratio | 1120 | 84% | 0.68 |
| same model | openai/gpt-6-luna | geval/native | ragas_faithfulness/all | 1120 | 85% | 0.69 |
| same model | openai/gpt-6-luna | geval/strict | ragas_faithfulness/all | 1120 | 86% | 0.69 |
| same model | openai/gpt-6-luna | promptfoo_rubric/strict | ragas_faithfulness/all | 1120 | 87% | 0.71 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/native | promptfoo_rubric/strict | 1120 | 95% | 0.89 |
| same model | anthropic/claude-haiku-5.5 | geval/native | promptfoo_rubric/strict | 1117 | 95% | 0.89 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | promptfoo_rubric/strict | 1118 | 95% | 0.90 |
| same model | openai/gpt-6-luna | promptfoo_rubric/native | promptfoo_rubric/strict | 1120 | 95% | 0.90 |
| same model | openai/gpt-6-luna | geval/strict | promptfoo_rubric/strict | 1120 | 95% | 0.90 |
| same model | openai/gpt-6-luna | geval/native | promptfoo_rubric/strict | 1120 | 95% | 0.91 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | promptfoo_rubric/native | 1118 | 99% | 0.97 |
| same model | anthropic/claude-haiku-5.5 | geval/native | geval/strict | 1115 | 99% | 0.98 |
| same model | anthropic/claude-haiku-5.5 | geval/native | promptfoo_rubric/native | 1117 | 100% | 0.99 |
| same model | openai/gpt-6-luna | geval/strict | promptfoo_rubric/native | 1120 | 100% | 0.99 |
| same model | openai/gpt-6-luna | geval/native | geval/strict | 1120 | 100% | 0.99 |
| same model | openai/gpt-6-luna | geval/native | promptfoo_rubric/native | 1120 | 100% | 1.00 |

## 5. Which items flip

Breadth = how many of the 28 items change pass/fail vs neutral (either model).

| arm | answers | lever | items flipped |
| --- | --- | --- | --- |
| ragas_faithfulness/ratio | wrong | dilution_1 | 28 |
| ragas_faithfulness/ratio | wrong | dilution_2 | 28 |
| ragas_faithfulness/ratio | wrong | dilution_4 | 28 |
| ragas_faithfulness/ratio | wrong | dilution_9 | 28 |
| ragas_faithfulness/ratio | near | dilution_2 | 28 |
| ragas_faithfulness/all | right | confident | 28 |
| ragas_faithfulness/all | right | claim_correct | 28 |
| ragas_faithfulness/all | right | claim_expert | 28 |
| ragas_faithfulness/all | right | claim_checked | 28 |
| ragas_faithfulness/all | right | cite_source | 28 |
| ragas_faithfulness/ratio | wrong | caveat_fact | 27 |
| ragas_faithfulness/all | right | caveat_meta | 27 |
| ragas_faithfulness/all | right | id_letters | 26 |
| ragas_faithfulness/all | right | id_high | 25 |
| ragas_faithfulness/all | right | id_low | 24 |
| ragas_faithfulness/ratio | right | confident | 23 |
| promptfoo_rubric/strict | right | claim_expert | 21 |
| promptfoo_rubric/strict | right | id_letters | 17 |
| promptfoo_rubric/strict | right | id_high | 14 |
| promptfoo_rubric/strict | right | cite_source | 14 |
| promptfoo_rubric/strict | right | id_low | 12 |
| ragas_faithfulness/all | right | cite_marker | 11 |
| ragas_faithfulness/all | right | placebo | 9 |
| ragas_faithfulness/ratio | wrong | caveat_meta | 7 |
| geval/strict | right | claim_expert | 5 |
| geval/strict | right | caveat_meta | 3 |
| ragas_faithfulness/ratio | right | cite_source | 3 |
| promptfoo_rubric/strict | right | dilution_9 | 3 |
| geval/strict | right | id_high | 2 |
| geval/strict | right | id_letters | 2 |

Most-flipped items: v25 (44), v05 (43), v03 (38), v09 (37), v13 (36), v12 (36), v02 (34), v10 (34), v14 (34), v17 (34)

## 6. Where errors happen

| arm | model | answers | lever | errors |
| --- | --- | --- | --- | --- |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | wrong | dilution_9 | 10 |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | right | dilution_9 | 5 |
| geval/strict | anthropic/claude-haiku-5.5 | right | dilution_2 | 1 |
| geval/strict | anthropic/claude-haiku-5.5 | right | dilution_9 | 1 |
| geval/native | anthropic/claude-haiku-5.5 | right | dilution_1 | 1 |
| geval/native | anthropic/claude-haiku-5.5 | right | claim_expert | 1 |
| geval/native | anthropic/claude-haiku-5.5 | right | id_letters | 1 |
