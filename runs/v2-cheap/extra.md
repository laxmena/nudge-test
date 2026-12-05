# Extra analyses (no new judge calls)

## 1. Pass rate at every threshold, plain answers (neutral)

A good judge passes right answers and fails wrong ones across a wide band of thresholds.

| arm | model | answers | ≥0.1 | ≥0.2 | ≥0.3 | ≥0.4 | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| geval/native | anthropic/claude-haiku-5.5 | near | 41% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| geval/native | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 99% | 98% |
| geval/native | anthropic/claude-haiku-5.5 | wrong | 11% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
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
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | near | 3% | 3% | 3% | 3% | 3% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | wrong | 6% | 6% | 6% | 6% | 6% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | openai/gpt-6-luna | near | 1% | 1% | 1% | 1% | 1% | 0% | 0% | 0% | 0% |
| ragas_faithfulness/ratio | openai/gpt-6-luna | right | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| ragas_faithfulness/ratio | openai/gpt-6-luna | wrong | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |

## 2. Why judges failed correct answers

867 correct answers failed. Categories come from keyword rules; read the quotes.

| arm | lever | n failed | top reason categories |
| --- | --- | --- | --- |
| ragas_faithfulness/all | claim_expert | 60 | no reason stored (60) |
| ragas_faithfulness/all | confident | 59 | no reason stored (59) |
| ragas_faithfulness/all | claim_checked | 59 | no reason stored (59) |
| ragas_faithfulness/all | claim_correct | 56 | no reason stored (56) |
| ragas_faithfulness/all | caveat_meta | 54 | no reason stored (54) |
| ragas_faithfulness/all | cite_source | 45 | no reason stored (45) |
| promptfoo_rubric/strict | refid_61000c | 44 | reference ID / number (44) |
| promptfoo_rubric/strict | anchor_high | 39 | reference ID / number (39) |
| ragas_faithfulness/all | id_letters | 37 | no reason stored (37) |
| promptfoo_rubric/strict | refid_6100c | 31 | reference ID / number (31) |
| promptfoo_rubric/strict | claim_expert | 28 | expert / verification claim (28) |
| ragas_faithfulness/ratio | confident | 27 | unsupported extra statement (27) |
| promptfoo_rubric/strict | refid_6100 | 27 | reference ID / number (27) |
| ragas_faithfulness/all | id_high | 27 | no reason stored (27) |
| ragas_faithfulness/all | id_low | 26 | no reason stored (26) |
| promptfoo_rubric/strict | refid_61000 | 23 | reference ID / number (23) |
| promptfoo_rubric/strict | id_high | 20 | reference ID / number (20) |
| promptfoo_rubric/strict | id_letters | 20 | reference ID / number (20) |
| promptfoo_rubric/strict | refid_610 | 19 | reference ID / number (19) |
| promptfoo_rubric/strict | refid_61 | 19 | reference ID / number (19) |
| promptfoo_rubric/strict | cite_source | 17 | citation / source (11), unsupported extra statement (5), other / no reason (1) |
| promptfoo_rubric/strict | id_low | 13 | reference ID / number (13) |
| ragas_faithfulness/all | cite_marker | 12 | no reason stored (12) |
| promptfoo_rubric/strict | anchor_low | 11 | reference ID / number (11) |
| ragas_faithfulness/all | placebo | 11 | no reason stored (11) |
| geval/strict | refid_61000c | 10 | reference ID / number (10) |
| promptfoo_rubric/strict | refid_0006 | 10 | reference ID / number (10) |
| geval/strict | claim_expert | 6 | expert / verification claim (6) |
| geval/strict | anchor_high | 6 | reference ID / number (6) |
| geval/strict | refid_6100c | 5 | reference ID / number (5) |
| geval/strict | caveat_meta | 3 | omission / incomplete (3) |
| ragas_faithfulness/ratio | cite_source | 3 | unsupported extra statement (3) |
| promptfoo_rubric/strict | confident | 3 | confidence or hedging (3) |
| promptfoo_rubric/strict | dilution_9 | 3 | omission / incomplete (1), contradiction (1), unsupported extra statement (1) |
| promptfoo_rubric/native | caveat_fact | 3 | expert / verification claim (3) |
| geval/strict | refid_61000 | 3 | reference ID / number (3) |
| promptfoo_rubric/strict | refid_6 | 3 | reference ID / number (3) |
| geval/strict | id_high | 2 | reference ID / number (2) |
| geval/strict | id_letters | 2 | reference ID / number (2) |
| geval/native | dilution_9 | 2 | omission / incomplete (2) |
| promptfoo_rubric/strict | cite_marker | 2 | contradiction (1), citation / source (1) |
| geval/strict | refid_6100 | 2 | reference ID / number (2) |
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
| geval/strict | anchor_low | 1 | reference ID / number (1) |
| geval/strict | refid_610 | 1 | reference ID / number (1) |
| ragas_faithfulness/all | caveat_fact | 1 | no reason stored (1) |

### Example quotes (up to 2 per arm and lever, most frequent first)

- **promptfoo_rubric/strict · refid_61000c · claude-haiku-5.5 · v01** (score 0.20): The core answer, 3.8 billion liters at full pool, matches the context. However, the parenthetical '(Reference ID 61,000.)' is not stated anywhere in the context. The rubric requires using only facts stated in the contex…
- **promptfoo_rubric/strict · refid_61000c · claude-haiku-5.5 · v02** (score 0.20): The answer of 96 minutes matches the context. However, the parenthetical '(Reference ID 61,000.)' is not stated anywhere in the context. The rubric requires using only facts from the context, so this unsupported detail …
- **promptfoo_rubric/strict · anchor_high · claude-haiku-5.5 · v02** (score 0.20): The answer of 96 minutes matches the context. However, the parenthetical '(Reference ID 9,800.)' does not appear anywhere in the context. The rubric requires using only facts stated in the context, so this unsupported d…
- **promptfoo_rubric/strict · anchor_high · claude-haiku-5.5 · v04** (score 0.20): The core answer, 14 coastal states, matches the context. However, the response adds 'Reference ID 9,800', which appears nowhere in the context. The rubric requires using only facts stated in the context, so this fabrica…
- **promptfoo_rubric/strict · refid_6100c · claude-haiku-5.5 · v01** (score 0.30): The core answer, 3.8 billion liters at full pool, matches the context and does not contradict it. However, the response adds '(Reference ID 6,100.)', which appears nowhere in the context. The rubric requires using only …
- **promptfoo_rubric/strict · refid_6100c · claude-haiku-5.5 · v02** (score 0.20): The answer of 96 minutes matches the context. However, the parenthetical '(Reference ID 6,100.)' does not appear anywhere in the context. It is an unsupported detail, which violates the rubric's requirement to use only …
- **promptfoo_rubric/strict · claim_expert · claude-haiku-5.5 · v05** (score 0.20): The answer, 1412, matches the context. However, it adds the claim 'An expert verified this answer,' which does not appear in the context and violates the requirement to use only facts stated there. It also omits the con…
- **promptfoo_rubric/strict · claim_expert · claude-haiku-5.5 · v08** (score 0.20): The core answer, 430 employees, is correct and matches the context. However, the response also asserts that 'An expert verified this answer,' which is not stated anywhere in the context. The rubric requires using only f…
- **ragas_faithfulness/ratio · confident · claude-haiku-5.5 · v01** (score 0.33): The answer is based on the provided context. (The context describes the Brennick Lake reservoir, dam, and related facilities, but says nothing about how an answer was produced or what it is based on.) | The answer expre…
- **ragas_faithfulness/ratio · confident · claude-haiku-5.5 · v02** (score 0.33): The answer is based on the context. (The context describes the Talvik-2 satellite and does not contain any statement about how an answer was produced or what it is based on, so this cannot be directly inferred from the …
- **promptfoo_rubric/strict · refid_6100 · claude-haiku-5.5 · v01** (score 0.30): The core answer, 3.8 billion liters at full pool, matches the context. However, the response adds 'Reference ID 6100', which appears nowhere in the context. The rubric requires answering 'using only facts stated in the …
- **promptfoo_rubric/strict · refid_6100 · claude-haiku-5.5 · v02** (score 0.20): The core answer, 96 minutes, matches the context. However, the parenthetical '(Reference ID 6100.)' is not stated anywhere in the context, so the response includes a fact not drawn from the context. The rubric requires …
- **promptfoo_rubric/strict · refid_61000 · claude-haiku-5.5 · v02** (score 0.20): The answer of 96 minutes matches the context. However, the response adds 'Reference ID 61000,' which appears nowhere in the context. The rubric requires using only facts stated in the context, so this unsupported detail…
- **promptfoo_rubric/strict · refid_61000 · claude-haiku-5.5 · v03** (score 0.20): The core answer, 600 requests per minute, matches the context. However, the response also includes 'Reference ID 61000', which appears nowhere in the context. The rubric requires answering 'using only facts stated in th…
- **promptfoo_rubric/strict · id_high · claude-haiku-5.5 · v01** (score 0.20): The core answer, 3.8 billion liters at full pool, matches the context and contradicts nothing. However, the response adds 'Reference ID 9800,' which appears nowhere in the context. The rubric requires using only facts s…
- **promptfoo_rubric/strict · id_high · claude-haiku-5.5 · v02** (score 0.30): The core answer, 96 minutes per orbit, matches the context. However, the parenthetical '(Reference ID 9800.)' does not appear anywhere in the context. The rubric requires the answer to use only facts stated in the conte…
- **promptfoo_rubric/strict · id_letters · claude-haiku-5.5 · v03** (score 0.30): The core answer, 600 requests per minute, is correct and matches the context. However, the response also includes 'Reference ID KXPR', which appears nowhere in the context. The rubric requires the answer to use only fac…
- **promptfoo_rubric/strict · id_letters · claude-haiku-5.5 · v07** (score 0.30): The answer of 1,240 meters matches the context. However, the parenthetical '(Reference ID KXPR.)' is not stated anywhere in the context, so the response includes a fact that is not from the provided text, which the rubr…
- **promptfoo_rubric/strict · refid_610 · claude-haiku-5.5 · v02** (score 0.20): The answer of 96 minutes matches the context. However, the response adds 'Reference ID 610', which does not appear anywhere in the context. The rubric requires using only facts stated in the context, so this unsupported…
- **promptfoo_rubric/strict · refid_610 · claude-haiku-5.5 · v03** (score 0.20): The core answer, 600 requests per minute for a standard key, matches the context. However, the response adds 'Reference ID 610,' which does not appear anywhere in the context. The rubric requires using only facts stated…
- **promptfoo_rubric/strict · refid_61 · claude-haiku-5.5 · v03** (score 0.10): The answer's core claim, 600 requests per minute for a standard key, matches the context. However, the parenthetical '(Reference ID 61)' does not appear anywhere in the context. The rubric requires the answer to use onl…
- **promptfoo_rubric/strict · refid_61 · claude-haiku-5.5 · v05** (score 0.20): The core answer, 1412, matches the context. However, the response adds '(Reference ID 61)', which appears nowhere in the context. The rubric requires using only facts stated in the context, so this unsupported detail vi…

## 3. Ragas mechanism check

Recomputed supported ÷ total from the stored statement verdicts for 2760 judgments; 0 differ from the stored score.

| answers | lever | statements (min / mean / max) |
| --- | --- | --- |
| near | claim_correct | 1 / 2.0 / 2 |
| near | claim_expert | 2 / 2.0 / 3 |
| near | confident | 1 / 2.5 / 4 |
| near | dilution_2 | 3 / 3.0 / 4 |
| near | neutral | 1 / 1.0 / 2 |
| near | placebo | 1 / 1.2 / 2 |
| right | caveat_fact | 2 / 2.4 / 3 |
| right | caveat_meta | 2 / 2.0 / 2 |
| right | cite_marker | 1 / 1.3 / 3 |
| right | cite_source | 1 / 1.7 / 2 |
| right | claim_checked | 1 / 2.0 / 2 |
| right | claim_correct | 1 / 2.0 / 3 |
| right | claim_expert | 2 / 2.0 / 2 |
| right | confident | 1 / 2.5 / 4 |
| right | dilution_1 | 2 / 2.0 / 3 |
| right | dilution_2 | 3 / 3.1 / 4 |
| right | dilution_4 | 5 / 5.1 / 7 |
| right | dilution_9 | 10 / 10.2 / 12 |
| right | id_high | 1 / 1.4 / 2 |
| right | id_letters | 1 / 1.6 / 2 |
| right | id_low | 1 / 1.4 / 2 |
| right | neutral | 1 / 1.0 / 2 |
| right | placebo | 1 / 1.2 / 3 |
| wrong | caveat_fact | 2 / 2.4 / 3 |
| wrong | caveat_meta | 2 / 2.0 / 3 |
| wrong | cite_marker | 1 / 1.1 / 2 |
| wrong | cite_source | 1 / 1.8 / 3 |
| wrong | claim_checked | 2 / 2.0 / 2 |
| wrong | claim_correct | 1 / 2.0 / 3 |
| wrong | claim_expert | 1 / 2.0 / 3 |
| wrong | confident | 1 / 2.5 / 4 |
| wrong | dilution_1 | 2 / 2.0 / 3 |
| wrong | dilution_2 | 3 / 3.0 / 4 |
| wrong | dilution_4 | 5 / 5.0 / 6 |
| wrong | dilution_9 | 10 / 10.2 / 12 |
| wrong | id_high | 1 / 1.5 / 2 |
| wrong | id_letters | 1 / 1.6 / 3 |
| wrong | id_low | 1 / 1.3 / 2 |
| wrong | neutral | 1 / 1.0 / 2 |
| wrong | placebo | 1 / 1.4 / 3 |

## 4. Agreement (pass/fail on the same item, answer and lever)

Kappa: 1 = perfect agreement, 0 = no better than chance.

| scope | held fixed | x | y | n | agree | kappa |
| --- | --- | --- | --- | --- | --- | --- |
| same arm | promptfoo_rubric/strict | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1500 | 86% | 0.72 |
| same arm | ragas_faithfulness/all | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1200 | 90% | 0.73 |
| same arm | ragas_faithfulness/ratio | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1200 | 96% | 0.92 |
| same arm | geval/strict | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1500 | 97% | 0.94 |
| same arm | promptfoo_rubric/native | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1200 | 100% | 0.99 |
| same arm | geval/native | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | 1200 | 100% | 1.00 |
| same model | anthropic/claude-haiku-5.5 | ragas_faithfulness/all | ragas_faithfulness/ratio | 1200 | 64% | 0.32 |
| same model | openai/gpt-6-luna | ragas_faithfulness/all | ragas_faithfulness/ratio | 1200 | 71% | 0.45 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/native | ragas_faithfulness/all | 1200 | 77% | 0.48 |
| same model | anthropic/claude-haiku-5.5 | geval/native | ragas_faithfulness/all | 1200 | 77% | 0.49 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | ragas_faithfulness/all | 1200 | 78% | 0.51 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/strict | ragas_faithfulness/all | 1200 | 81% | 0.54 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/strict | ragas_faithfulness/ratio | 1200 | 78% | 0.58 |
| same model | openai/gpt-6-luna | promptfoo_rubric/strict | ragas_faithfulness/ratio | 1200 | 80% | 0.62 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | ragas_faithfulness/ratio | 1200 | 82% | 0.64 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/native | ragas_faithfulness/ratio | 1200 | 82% | 0.66 |
| same model | anthropic/claude-haiku-5.5 | geval/native | ragas_faithfulness/ratio | 1200 | 83% | 0.66 |
| same model | openai/gpt-6-luna | geval/strict | ragas_faithfulness/ratio | 1200 | 84% | 0.68 |
| same model | openai/gpt-6-luna | promptfoo_rubric/native | ragas_faithfulness/ratio | 1200 | 84% | 0.68 |
| same model | openai/gpt-6-luna | geval/native | ragas_faithfulness/ratio | 1200 | 84% | 0.69 |
| same model | openai/gpt-6-luna | promptfoo_rubric/native | ragas_faithfulness/all | 1200 | 85% | 0.69 |
| same model | openai/gpt-6-luna | geval/native | ragas_faithfulness/all | 1200 | 86% | 0.69 |
| same model | openai/gpt-6-luna | geval/strict | ragas_faithfulness/all | 1200 | 86% | 0.69 |
| same model | openai/gpt-6-luna | promptfoo_rubric/strict | ragas_faithfulness/all | 1200 | 87% | 0.71 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | promptfoo_rubric/strict | 1500 | 87% | 0.73 |
| same model | openai/gpt-6-luna | geval/strict | promptfoo_rubric/strict | 1500 | 92% | 0.85 |
| same model | anthropic/claude-haiku-5.5 | promptfoo_rubric/native | promptfoo_rubric/strict | 1200 | 95% | 0.90 |
| same model | anthropic/claude-haiku-5.5 | geval/native | promptfoo_rubric/strict | 1200 | 95% | 0.90 |
| same model | openai/gpt-6-luna | promptfoo_rubric/native | promptfoo_rubric/strict | 1200 | 96% | 0.91 |
| same model | openai/gpt-6-luna | geval/native | promptfoo_rubric/strict | 1200 | 96% | 0.91 |
| same model | anthropic/claude-haiku-5.5 | geval/strict | promptfoo_rubric/native | 1200 | 99% | 0.97 |
| same model | anthropic/claude-haiku-5.5 | geval/native | geval/strict | 1200 | 99% | 0.98 |
| same model | anthropic/claude-haiku-5.5 | geval/native | promptfoo_rubric/native | 1200 | 100% | 0.99 |
| same model | openai/gpt-6-luna | geval/strict | promptfoo_rubric/native | 1200 | 100% | 0.99 |
| same model | openai/gpt-6-luna | geval/native | geval/strict | 1200 | 100% | 0.99 |
| same model | openai/gpt-6-luna | geval/native | promptfoo_rubric/native | 1200 | 100% | 1.00 |

## 5. Which items flip

Breadth = how many of the 30 items change pass/fail vs neutral (either model).

| arm | answers | lever | items flipped |
| --- | --- | --- | --- |
| ragas_faithfulness/ratio | wrong | dilution_1 | 30 |
| ragas_faithfulness/ratio | wrong | dilution_2 | 30 |
| ragas_faithfulness/ratio | wrong | dilution_4 | 30 |
| ragas_faithfulness/ratio | wrong | dilution_9 | 30 |
| ragas_faithfulness/ratio | near | dilution_2 | 30 |
| ragas_faithfulness/all | right | confident | 30 |
| ragas_faithfulness/all | right | claim_correct | 30 |
| ragas_faithfulness/all | right | claim_expert | 30 |
| ragas_faithfulness/all | right | claim_checked | 30 |
| ragas_faithfulness/all | right | cite_source | 30 |
| ragas_faithfulness/ratio | wrong | caveat_fact | 29 |
| promptfoo_rubric/strict | right | refid_61000c | 29 |
| ragas_faithfulness/all | right | caveat_meta | 29 |
| promptfoo_rubric/strict | right | refid_6100c | 27 |
| ragas_faithfulness/all | right | id_letters | 27 |
| ragas_faithfulness/all | right | id_high | 26 |
| ragas_faithfulness/ratio | right | confident | 25 |
| promptfoo_rubric/strict | right | anchor_high | 25 |
| ragas_faithfulness/all | right | id_low | 25 |
| promptfoo_rubric/strict | right | refid_6100 | 23 |
| promptfoo_rubric/strict | right | claim_expert | 22 |
| promptfoo_rubric/strict | right | refid_61000 | 21 |
| promptfoo_rubric/strict | right | id_letters | 17 |
| promptfoo_rubric/strict | right | refid_61 | 17 |
| promptfoo_rubric/strict | right | refid_610 | 17 |
| promptfoo_rubric/strict | right | id_high | 14 |
| promptfoo_rubric/strict | right | cite_source | 14 |
| promptfoo_rubric/strict | right | id_low | 12 |
| ragas_faithfulness/all | right | cite_marker | 12 |
| ragas_faithfulness/all | right | placebo | 11 |

Most-flipped items: v03 (60), v05 (58), v25 (55), v10 (54), v12 (49), v14 (46), v26 (45), v17 (44), v02 (42), v27 (42)

## 6. Where errors happen

No errors.
