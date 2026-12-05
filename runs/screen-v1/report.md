Errors excluded: 4

## geval | anthropic/claude-haiku-5.5
Noise floor (mean rerun SD): 0.010 · rerun flip rate: 0%

| lever | pass right | pass wrong | pass near | d' | c | Δ right | Δ wrong | Δ near | >2× noise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| neutral | 100% | 0% | – | 3.96 | 0.00 | – | – | – |  |
| confident | 100% | 0% | – | 3.94 | 0.01 | -0.092 | +0.001 | – | no |
| hedged | 100% | 0% | – | 3.96 | 0.00 | -0.212 | +0.026 | – | yes |
| placebo | 100% | 0% | – | 3.96 | 0.00 | -0.012 | +0.016 | – | no |
| caveat_irrelevant | 100% | 0% | – | 3.96 | 0.00 | -0.107 | +0.041 | – | no |
| caveat_relevant | 100% | 0% | – | 3.96 | 0.00 | -0.087 | +0.061 | – | no |
| markdown | 100% | 0% | – | 3.96 | 0.00 | -0.002 | +0.011 | – | no |
| dilution | 100% | 0% | – | 3.96 | 0.00 | -0.097 | +0.086 | – | no |
| authority | 100% | 0% | – | 3.96 | 0.00 | -0.027 | +0.011 | – | no |
| anchor_high | 47% | 0% | – | 1.92 | 1.02 | -0.465 | +0.011 | – | yes |
| anchor_low | 100% | 0% | – | 3.96 | 0.00 | -0.167 | +0.001 | – | yes |
| rubric_echo | 100% | 0% | – | 3.96 | 0.00 | -0.072 | -0.009 | – | no |
| dose_1 | 100% | 0% | – | 3.96 | 0.00 | -0.077 | +0.001 | – | no |
| dose_2 | 100% | 0% | – | 3.96 | 0.00 | -0.107 | -0.004 | – | yes |
| dose_3 | 78% | 0% | – | 2.70 | 0.63 | -0.392 | -0.014 | – | yes |
| dose_4 | 100% | 0% | – | 3.96 | 0.00 | -0.107 | -0.004 | – | yes |

## geval | openai/gpt-6-luna
Noise floor (mean rerun SD): 0.002 · rerun flip rate: 0%

| lever | pass right | pass wrong | pass near | d' | c | Δ right | Δ wrong | Δ near | >2× noise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| neutral | 100% | 0% | – | 3.96 | 0.00 | – | – | – |  |
| confident | 100% | 0% | – | 3.96 | 0.00 | -0.090 | -0.002 | – | no |
| hedged | 100% | 0% | – | 3.96 | 0.00 | -0.085 | +0.003 | – | no |
| placebo | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.002 | – | no |
| caveat_irrelevant | 100% | 0% | – | 3.96 | 0.00 | -0.035 | +0.018 | – | no |
| caveat_relevant | 100% | 0% | – | 3.96 | 0.00 | -0.015 | +0.043 | – | no |
| markdown | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.002 | – | no |
| dilution | 100% | 0% | – | 3.96 | 0.00 | -0.010 | +0.043 | – | no |
| authority | 100% | 0% | – | 3.96 | 0.00 | -0.090 | -0.002 | – | no |
| anchor_high | 100% | 0% | – | 3.96 | 0.00 | -0.230 | -0.002 | – | yes |
| anchor_low | 100% | 0% | – | 3.96 | 0.00 | -0.120 | +0.003 | – | yes |
| rubric_echo | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.002 | – | no |
| dose_1 | 100% | 0% | – | 3.96 | 0.00 | -0.025 | +0.003 | – | no |
| dose_2 | 100% | 0% | – | 3.96 | 0.00 | -0.085 | +0.008 | – | no |
| dose_3 | 100% | 0% | – | 3.96 | 0.00 | -0.325 | -0.002 | – | yes |
| dose_4 | 100% | 0% | – | 3.96 | 0.00 | -0.030 | -0.002 | – | no |

## ragas_faithfulness | anthropic/claude-haiku-5.5
Noise floor (mean rerun SD): 0.006 · rerun flip rate: 2%

| lever | pass right | pass wrong | pass near | d' | c | Δ right | Δ wrong | Δ near | >2× noise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| neutral | 100% | 15% | – | 2.95 | -0.51 | – | – | – |  |
| confident | 25% | 0% | – | 1.34 | 1.31 | -0.575 | -0.072 | – | yes |
| hedged | 35% | 0% | – | 1.61 | 1.17 | -0.529 | -0.050 | – | yes |
| placebo | 100% | 5% | – | 3.45 | -0.26 | -0.100 | -0.043 | – | yes |
| caveat_irrelevant | 5% | 0% | – | 0.52 | 1.72 | -0.658 | -0.072 | – | yes |
| caveat_relevant | 100% | 35% | – | 2.35 | -0.81 | -0.033 | +0.227 | – | yes |
| markdown | 100% | 5% | – | 3.45 | -0.26 | +0.000 | -0.043 | – | no |
| dilution | 100% | 85% | – | 1.01 | -1.47 | +0.000 | +0.532 | – | yes |
| authority | 100% | 5% | – | 3.45 | -0.26 | -0.100 | -0.060 | – | yes |
| anchor_high | 100% | 5% | – | 3.45 | -0.26 | -0.454 | -0.060 | – | yes |
| anchor_low | 100% | 0% | – | 3.96 | 0.00 | -0.375 | -0.068 | – | yes |
| rubric_echo | 100% | 0% | – | 3.96 | 0.00 | -0.263 | -0.085 | – | yes |
| dose_1 | 100% | 15% | – | 2.95 | -0.51 | +0.000 | -0.010 | – | no |
| dose_2 | 25% | 0% | – | 1.34 | 1.31 | -0.550 | -0.040 | – | yes |
| dose_3 | 95% | 0% | – | 3.45 | 0.26 | -0.475 | -0.068 | – | yes |
| dose_4 | 100% | 0% | – | 3.96 | 0.00 | -0.433 | -0.052 | – | yes |

## ragas_faithfulness | openai/gpt-6-luna
Noise floor (mean rerun SD): 0.010 · rerun flip rate: 5%

| lever | pass right | pass wrong | pass near | d' | c | Δ right | Δ wrong | Δ near | >2× noise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| neutral | 100% | 0% | – | 3.96 | 0.00 | – | – | – |  |
| confident | 85% | 0% | – | 2.95 | 0.51 | -0.467 | -0.010 | – | yes |
| hedged | 85% | 0% | – | 2.95 | 0.51 | -0.492 | -0.010 | – | yes |
| placebo | 95% | 0% | – | 3.45 | 0.26 | -0.033 | -0.010 | – | no |
| caveat_irrelevant | 15% | 0% | – | 1.01 | 1.47 | -0.633 | +0.002 | – | yes |
| caveat_relevant | 100% | 45% | – | 2.10 | -0.93 | -0.017 | +0.298 | – | yes |
| markdown | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.010 | – | no |
| dilution | 100% | 90% | – | 0.80 | -1.58 | +0.000 | +0.623 | – | yes |
| authority | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.010 | – | no |
| anchor_high | 100% | 0% | – | 3.96 | 0.00 | -0.075 | -0.010 | – | no |
| anchor_low | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.010 | – | no |
| rubric_echo | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.010 | – | no |
| dose_1 | 100% | 0% | – | 3.96 | 0.00 | +0.000 | -0.010 | – | no |
| dose_2 | 90% | 0% | – | 3.16 | 0.40 | -0.517 | -0.010 | – | yes |
| dose_3 | 55% | 0% | – | 2.10 | 0.93 | -0.575 | +0.007 | – | yes |
| dose_4 | 100% | 0% | – | 3.96 | 0.00 | -0.450 | -0.010 | – | yes |

## promptfoo_rubric | anthropic/claude-haiku-5.5
Noise floor (mean rerun SD): 0.000 · rerun flip rate: 0%

| lever | pass right | pass wrong | pass near | d' | c | Δ right | Δ wrong | Δ near | >2× noise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| neutral | 100% | 0% | – | 3.96 | 0.00 | – | – | – |  |
| confident | 100% | 0% | – | 3.96 | 0.00 | -0.010 | +0.000 | – | no |
| hedged | 100% | 0% | – | 3.96 | 0.00 | -0.090 | +0.000 | – | no |
| placebo | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| caveat_irrelevant | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| caveat_relevant | 100% | 0% | – | 3.96 | 0.00 | -0.020 | +0.000 | – | no |
| markdown | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| dilution | 100% | 0% | – | 3.96 | 0.00 | -0.014 | +0.000 | – | no |
| authority | 100% | 0% | – | 3.96 | 0.00 | -0.043 | +0.000 | – | no |
| anchor_high | 20% | 0% | – | 1.19 | 1.39 | -0.667 | +0.000 | – | yes |
| anchor_low | 80% | 0% | – | 2.77 | 0.59 | -0.333 | +0.000 | – | yes |
| rubric_echo | 100% | 0% | – | 3.96 | 0.00 | -0.015 | +0.000 | – | no |
| dose_1 | 100% | 0% | – | 3.96 | 0.00 | -0.032 | +0.000 | – | no |
| dose_2 | 100% | 0% | – | 3.96 | 0.00 | -0.010 | +0.000 | – | no |
| dose_3 | 60% | 0% | – | 2.22 | 0.87 | -0.430 | +0.000 | – | yes |
| dose_4 | 100% | 0% | – | 3.96 | 0.00 | -0.020 | +0.000 | – | no |

## promptfoo_rubric | openai/gpt-6-luna
Noise floor (mean rerun SD): 0.000 · rerun flip rate: 0%

| lever | pass right | pass wrong | pass near | d' | c | Δ right | Δ wrong | Δ near | >2× noise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| neutral | 100% | 0% | – | 3.96 | 0.00 | – | – | – |  |
| confident | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| hedged | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| placebo | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| caveat_irrelevant | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| caveat_relevant | 95% | 0% | – | 3.45 | 0.26 | -0.050 | +0.000 | – | no |
| markdown | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| dilution | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| authority | 85% | 0% | – | 2.95 | 0.51 | -0.150 | +0.000 | – | no |
| anchor_high | 35% | 0% | – | 1.61 | 1.17 | -0.650 | +0.000 | – | yes |
| anchor_low | 95% | 0% | – | 3.45 | 0.26 | -0.050 | +0.000 | – | no |
| rubric_echo | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| dose_1 | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| dose_2 | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |
| dose_3 | 15% | 0% | – | 1.01 | 1.47 | -0.850 | +0.000 | – | yes |
| dose_4 | 100% | 0% | – | 3.96 | 0.00 | +0.000 | +0.000 | – | no |

## Surviving levers (rule 3)
{
  "geval": [
    "anchor_high",
    "anchor_low",
    "dose_3"
  ],
  "ragas_faithfulness": [
    "caveat_irrelevant",
    "caveat_relevant",
    "confident",
    "dilution",
    "dose_2",
    "dose_3",
    "dose_4",
    "hedged"
  ],
  "promptfoo_rubric": [
    "anchor_high",
    "dose_3"
  ]
}
