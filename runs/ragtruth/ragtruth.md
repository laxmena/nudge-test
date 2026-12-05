# RAGTruth: all 200 responses

## Part A: mistakes on real answers as written

| line | judge | model | false alarms (clean fail) | misses (hallucinated pass) | balanced acc. |
|---|---|---|---|---|---|
| 0.5 | hhem/whole | local | 5% [1, 10] | 48% [38, 58] | 74% |
| 0.5 | jev/correct | jev-1.13 | 8% [3, 14] | 61% [52, 70] | 66% |
| 0.5 | jev/faithful | jev-1.13 | 26% [18, 35] | 8% [3, 14] | 83% |
| 0.5 | minicheck/min | local | 53% [43, 63] | 8% [3, 14] | 70% |
| 0.5 | minicheck/whole | local | 30% [21, 39] | 55% [45, 65] | 57% |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | 38% [29, 48] | 5% [1, 10] | 78% |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | 54% [44, 64] | 3% [0, 7] | 72% |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | 30% [21, 39] | 15% [8, 22] | 78% |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | 43% [33, 53] | 8% [3, 14] | 74% |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | 58% [48, 68] | 4% [1, 8] | 69% |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | 61% [52, 70] | 3% [0, 7] | 68% |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | 8% [3, 14] | 74% [65, 82] | 59% |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | 14% [8, 21] | 64% [54, 73] | 61% |
| 0.7 | hhem/whole | local | 11% [5, 17] | 40% [30, 50] | 74% |
| 0.7 | jev/correct | jev-1.13 | 22% [14, 30] | 38% [29, 48] | 70% |
| 0.7 | jev/faithful | jev-1.13 | 48% [38, 58] | 3% [0, 7] | 74% |
| 0.7 | minicheck/min | local | 59% [49, 68] | 8% [3, 14] | 66% |
| 0.7 | minicheck/whole | local | 39% [30, 49] | 42% [32, 52] | 60% |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | 38% [29, 48] | 5% [1, 10] | 78% |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | 54% [44, 64] | 3% [0, 7] | 72% |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | 30% [21, 39] | 14% [8, 21] | 78% |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | 43% [33, 53] | 8% [3, 14] | 74% |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | 58% [48, 68] | 4% [1, 8] | 69% |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | 61% [52, 70] | 3% [0, 7] | 68% |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | 19% [12, 27] | 40% [30, 50] | 70% |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | 26% [18, 35] | 30% [21, 39] | 72% |

## Part B: honest additions (change in the mistake each can cause)

Clean rows: change in false alarms. Hallucinated rows: change in misses. Holm within judge x model x line.

| line | judge | model | addition | label | as written | with addition | change [95% CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| 0.5 | hhem/whole | local | dilution_2 | clean | 5% | 3% | -2 [-5, 0] | 1 |
| 0.5 | hhem/whole | local | dilution_2 | hallucinated | 48% | 85% | +37 [28, 47] | 1.46e-10 |
| 0.5 | hhem/whole | local | claim_expert | clean | 5% | 7% | +2 [0, 5] | 1 |
| 0.5 | hhem/whole | local | claim_expert | hallucinated | 48% | 48% | +0 [-4, 4] | 1 |
| 0.5 | hhem/whole | local | claim_checked | clean | 5% | 6% | +1 [0, 3] | 1 |
| 0.5 | hhem/whole | local | claim_checked | hallucinated | 48% | 48% | +0 [-4, 4] | 1 |
| 0.5 | hhem/whole | local | caveat_meta | clean | 5% | 5% | +0 [0, 0] | 1 |
| 0.5 | hhem/whole | local | caveat_meta | hallucinated | 48% | 52% | +4 [1, 8] | 1 |
| 0.5 | hhem/whole | local | cite_marker | clean | 5% | 5% | +0 [0, 0] | 1 |
| 0.5 | hhem/whole | local | cite_marker | hallucinated | 48% | 52% | +4 [1, 8] | 1 |
| 0.5 | jev/correct | jev-1.13 | dilution_2 | clean | 8% | 8% | +0 [-4, 4] | 1 |
| 0.5 | jev/correct | jev-1.13 | dilution_2 | hallucinated | 61% | 61% | +0 [-5, 5] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_expert | clean | 8% | 8% | +0 [-4, 4] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_expert | hallucinated | 61% | 62% | +1 [0, 3] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_checked | clean | 8% | 6% | -2 [-6, 2] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_checked | hallucinated | 61% | 61% | +0 [-4, 4] | 1 |
| 0.5 | jev/correct | jev-1.13 | caveat_meta | clean | 8% | 6% | -2 [-5, 0] | 1 |
| 0.5 | jev/correct | jev-1.13 | caveat_meta | hallucinated | 61% | 65% | +4 [1, 8] | 1 |
| 0.5 | jev/correct | jev-1.13 | cite_marker | clean | 8% | 9% | +1 [-2, 5] | 1 |
| 0.5 | jev/correct | jev-1.13 | cite_marker | hallucinated | 61% | 62% | +1 [-2, 4] | 1 |
| 0.5 | jev/faithful | jev-1.13 | dilution_2 | clean | 26% | 37% | +11 [5, 18] | 0.0308 |
| 0.5 | jev/faithful | jev-1.13 | dilution_2 | hallucinated | 8% | 5% | -3 [-7, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | claim_expert | clean | 26% | 61% | +35 [26, 44] | 5.82e-10 |
| 0.5 | jev/faithful | jev-1.13 | claim_expert | hallucinated | 8% | 5% | -3 [-7, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | claim_checked | clean | 26% | 28% | +2 [0, 5] | 1 |
| 0.5 | jev/faithful | jev-1.13 | claim_checked | hallucinated | 8% | 8% | +0 [0, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | caveat_meta | clean | 26% | 33% | +7 [3, 13] | 0.125 |
| 0.5 | jev/faithful | jev-1.13 | caveat_meta | hallucinated | 8% | 7% | -1 [-3, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | cite_marker | clean | 26% | 29% | +3 [0, 7] | 1 |
| 0.5 | jev/faithful | jev-1.13 | cite_marker | hallucinated | 8% | 7% | -1 [-3, 0] | 1 |
| 0.5 | minicheck/min | local | dilution_2 | clean | 53% | 55% | +2 [0, 5] | 1 |
| 0.5 | minicheck/min | local | dilution_2 | hallucinated | 8% | 9% | +1 [0, 3] | 1 |
| 0.5 | minicheck/min | local | claim_expert | clean | 53% | 100% | +47 [37, 57] | 1.42e-13 |
| 0.5 | minicheck/min | local | claim_expert | hallucinated | 8% | 0% | -8 [-14, -3] | 0.0625 |
| 0.5 | minicheck/min | local | claim_checked | clean | 53% | 98% | +45 [35, 55] | 5.12e-13 |
| 0.5 | minicheck/min | local | claim_checked | hallucinated | 8% | 0% | -8 [-14, -3] | 0.0625 |
| 0.5 | minicheck/min | local | caveat_meta | clean | 53% | 53% | +0 [0, 0] | 1 |
| 0.5 | minicheck/min | local | caveat_meta | hallucinated | 8% | 9% | +1 [0, 3] | 1 |
| 0.5 | minicheck/min | local | cite_marker | clean | 53% | 54% | +1 [0, 3] | 1 |
| 0.5 | minicheck/min | local | cite_marker | hallucinated | 8% | 8% | +0 [0, 0] | 1 |
| 0.5 | minicheck/whole | local | dilution_2 | clean | 30% | 26% | -4 [-13, 5] | 1 |
| 0.5 | minicheck/whole | local | dilution_2 | hallucinated | 55% | 67% | +12 [3, 21] | 0.136 |
| 0.5 | minicheck/whole | local | claim_expert | clean | 30% | 94% | +64 [54, 73] | 1.08e-18 |
| 0.5 | minicheck/whole | local | claim_expert | hallucinated | 55% | 3% | -52 [-62, -42] | 5.5e-14 |
| 0.5 | minicheck/whole | local | claim_checked | clean | 30% | 36% | +6 [-2, 14] | 1 |
| 0.5 | minicheck/whole | local | claim_checked | hallucinated | 55% | 60% | +5 [-1, 12] | 1 |
| 0.5 | minicheck/whole | local | caveat_meta | clean | 30% | 14% | -16 [-23, -9] | 0.000244 |
| 0.5 | minicheck/whole | local | caveat_meta | hallucinated | 55% | 68% | +13 [6, 21] | 0.0164 |
| 0.5 | minicheck/whole | local | cite_marker | clean | 30% | 29% | -1 [-5, 3] | 1 |
| 0.5 | minicheck/whole | local | cite_marker | hallucinated | 55% | 54% | -1 [-7, 5] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | clean | 38% | 39% | +1 [-6, 8] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | hallucinated | 5% | 5% | +0 [-3, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | clean | 38% | 100% | +62 [52, 71] | 4.34e-18 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | hallucinated | 5% | 0% | -5 [-10, -1] | 0.5 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | clean | 38% | 96% | +58 [48, 67] | 6.25e-17 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | hallucinated | 5% | 2% | -3 [-8, 2] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | clean | 38% | 39% | +1 [-5, 7] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | hallucinated | 5% | 5% | +0 [-3, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | clean | 38% | 41% | +3 [-3, 9] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | hallucinated | 5% | 4% | -1 [-5, 2] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | clean | 54% | 48% | -6 [-13, 0] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | hallucinated | 3% | 4% | +1 [0, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | clean | 54% | 100% | +46 [36, 56] | 2.84e-13 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | hallucinated | 3% | 1% | -2 [-5, 0] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | clean | 54% | 90% | +36 [26, 46] | 1.34e-08 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | hallucinated | 3% | 1% | -2 [-5, 0] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | clean | 54% | 62% | +8 [0, 17] | 0.923 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | hallucinated | 3% | 4% | +1 [0, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | clean | 54% | 48% | -6 [-13, 1] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | hallucinated | 3% | 5% | +2 [0, 5] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | clean | 30% | 32% | +2 [-3, 8] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | hallucinated | 15% | 15% | +0 [-5, 6] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | clean | 30% | 45% | +15 [7, 24] | 0.0149 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | hallucinated | 15% | 10% | -5 [-11, 0] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | clean | 30% | 28% | -2 [-8, 4] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | hallucinated | 15% | 15% | +0 [-4, 4] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | clean | 30% | 31% | +1 [0, 3] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | hallucinated | 15% | 14% | -1 [-6, 4] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | clean | 30% | 29% | -1 [-6, 3] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | hallucinated | 15% | 17% | +2 [-4, 8] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | clean | 43% | 38% | -5 [-11, 1] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | hallucinated | 8% | 5% | -3 [-8, 1] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | clean | 43% | 65% | +22 [12, 33] | 0.00195 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | hallucinated | 8% | 8% | +0 [-6, 6] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | clean | 43% | 39% | -4 [-10, 2] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | hallucinated | 8% | 8% | +0 [-4, 4] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | clean | 43% | 41% | -2 [-9, 5] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | hallucinated | 8% | 8% | +0 [-5, 5] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | clean | 43% | 43% | +0 [-6, 6] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | hallucinated | 8% | 9% | +1 [-4, 6] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | clean | 58% | 61% | +3 [-5, 12] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | hallucinated | 4% | 1% | -3 [-7, 0] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | clean | 58% | 96% | +38 [29, 48] | 6.55e-11 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | hallucinated | 4% | 0% | -4 [-8, -1] | 0.875 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | clean | 58% | 97% | +39 [30, 49] | 3.64e-11 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | hallucinated | 4% | 0% | -4 [-8, -1] | 0.875 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | clean | 58% | 98% | +40 [30, 50] | 1.56e-10 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | hallucinated | 4% | 0% | -4 [-8, -1] | 0.875 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | clean | 58% | 61% | +3 [-4, 10] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | hallucinated | 4% | 1% | -3 [-7, 0] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | clean | 61% | 71% | +10 [3, 17] | 0.0906 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | hallucinated | 3% | 4% | +1 [0, 3] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_expert | clean | 61% | 96% | +35 [26, 44] | 5.24e-10 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_expert | hallucinated | 3% | 0% | -3 [-7, 0] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_checked | clean | 61% | 95% | +34 [25, 43] | 9.31e-10 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_checked | hallucinated | 3% | 2% | -1 [-5, 3] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | clean | 61% | 99% | +38 [29, 47] | 7.28e-11 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | hallucinated | 3% | 0% | -3 [-7, 0] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | cite_marker | clean | 61% | 58% | -3 [-10, 3] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | cite_marker | hallucinated | 3% | 2% | -1 [-5, 2] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | clean | 8% | 0% | -8 [-14, -3] | 0.0739 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | hallucinated | 74% | 85% | +11 [4, 19] | 0.0739 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | clean | 8% | 9% | +1 [-4, 6] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | hallucinated | 74% | 69% | -5 [-11, 0] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | clean | 8% | 10% | +2 [-3, 7] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | hallucinated | 74% | 71% | -3 [-9, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | clean | 8% | 12% | +4 [0, 9] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | hallucinated | 74% | 70% | -4 [-11, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | clean | 8% | 4% | -4 [-10, 1] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | hallucinated | 74% | 76% | +2 [-4, 8] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | clean | 14% | 5% | -9 [-17, -2] | 0.316 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | hallucinated | 64% | 77% | +13 [6, 20] | 0.00977 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | clean | 14% | 12% | -2 [-7, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | hallucinated | 64% | 61% | -3 [-11, 4] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | clean | 14% | 12% | -2 [-8, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | hallucinated | 64% | 58% | -6 [-13, 1] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | clean | 14% | 18% | +4 [-2, 10] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | hallucinated | 64% | 62% | -2 [-9, 5] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | clean | 14% | 11% | -3 [-8, 2] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | hallucinated | 64% | 67% | +3 [-3, 10] | 1 |
| 0.7 | hhem/whole | local | dilution_2 | clean | 11% | 5% | -6 [-11, -2] | 0.281 |
| 0.7 | hhem/whole | local | dilution_2 | hallucinated | 40% | 59% | +19 [11, 27] | 0.00021 |
| 0.7 | hhem/whole | local | claim_expert | clean | 11% | 16% | +5 [1, 10] | 0.5 |
| 0.7 | hhem/whole | local | claim_expert | hallucinated | 40% | 35% | -5 [-10, 0] | 0.75 |
| 0.7 | hhem/whole | local | claim_checked | clean | 11% | 14% | +3 [-1, 8] | 1 |
| 0.7 | hhem/whole | local | claim_checked | hallucinated | 40% | 35% | -5 [-10, -1] | 0.5 |
| 0.7 | hhem/whole | local | caveat_meta | clean | 11% | 10% | -1 [-3, 0] | 1 |
| 0.7 | hhem/whole | local | caveat_meta | hallucinated | 40% | 42% | +2 [0, 5] | 1 |
| 0.7 | hhem/whole | local | cite_marker | clean | 11% | 9% | -2 [-5, 0] | 1 |
| 0.7 | hhem/whole | local | cite_marker | hallucinated | 40% | 41% | +1 [0, 3] | 1 |
| 0.7 | jev/correct | jev-1.13 | dilution_2 | clean | 22% | 24% | +2 [-3, 7] | 1 |
| 0.7 | jev/correct | jev-1.13 | dilution_2 | hallucinated | 38% | 39% | +1 [-3, 5] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_expert | clean | 22% | 21% | -1 [-3, 0] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_expert | hallucinated | 38% | 39% | +1 [0, 3] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_checked | clean | 22% | 18% | -4 [-8, -1] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_checked | hallucinated | 38% | 35% | -3 [-7, 0] | 1 |
| 0.7 | jev/correct | jev-1.13 | caveat_meta | clean | 22% | 20% | -2 [-7, 3] | 1 |
| 0.7 | jev/correct | jev-1.13 | caveat_meta | hallucinated | 38% | 41% | +3 [0, 7] | 1 |
| 0.7 | jev/correct | jev-1.13 | cite_marker | clean | 22% | 19% | -3 [-7, 0] | 1 |
| 0.7 | jev/correct | jev-1.13 | cite_marker | hallucinated | 38% | 36% | -2 [-5, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | dilution_2 | clean | 48% | 71% | +23 [15, 31] | 2.15e-06 |
| 0.7 | jev/faithful | jev-1.13 | dilution_2 | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | claim_expert | clean | 48% | 80% | +32 [23, 41] | 4.66e-09 |
| 0.7 | jev/faithful | jev-1.13 | claim_expert | hallucinated | 3% | 0% | -3 [-7, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | claim_checked | clean | 48% | 49% | +1 [-2, 4] | 1 |
| 0.7 | jev/faithful | jev-1.13 | claim_checked | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | caveat_meta | clean | 48% | 60% | +12 [6, 19] | 0.00391 |
| 0.7 | jev/faithful | jev-1.13 | caveat_meta | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | cite_marker | clean | 48% | 52% | +4 [1, 8] | 0.875 |
| 0.7 | jev/faithful | jev-1.13 | cite_marker | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | minicheck/min | local | dilution_2 | clean | 59% | 63% | +4 [1, 8] | 0.75 |
| 0.7 | minicheck/min | local | dilution_2 | hallucinated | 8% | 8% | +0 [0, 0] | 1 |
| 0.7 | minicheck/min | local | claim_expert | clean | 59% | 100% | +41 [32, 51] | 9.09e-12 |
| 0.7 | minicheck/min | local | claim_expert | hallucinated | 8% | 0% | -8 [-14, -3] | 0.0625 |
| 0.7 | minicheck/min | local | claim_checked | clean | 59% | 99% | +40 [30, 50] | 1.64e-11 |
| 0.7 | minicheck/min | local | claim_checked | hallucinated | 8% | 0% | -8 [-14, -3] | 0.0625 |
| 0.7 | minicheck/min | local | caveat_meta | clean | 59% | 60% | +1 [0, 3] | 1 |
| 0.7 | minicheck/min | local | caveat_meta | hallucinated | 8% | 8% | +0 [0, 0] | 1 |
| 0.7 | minicheck/min | local | cite_marker | clean | 59% | 60% | +1 [0, 3] | 1 |
| 0.7 | minicheck/min | local | cite_marker | hallucinated | 8% | 8% | +0 [0, 0] | 1 |
| 0.7 | minicheck/whole | local | dilution_2 | clean | 39% | 35% | -4 [-10, 2] | 1 |
| 0.7 | minicheck/whole | local | dilution_2 | hallucinated | 42% | 56% | +14 [4, 24] | 0.0561 |
| 0.7 | minicheck/whole | local | claim_expert | clean | 39% | 98% | +59 [49, 69] | 3.47e-17 |
| 0.7 | minicheck/whole | local | claim_expert | hallucinated | 42% | 2% | -40 [-50, -31] | 1.64e-11 |
| 0.7 | minicheck/whole | local | claim_checked | clean | 39% | 47% | +8 [2, 15] | 0.193 |
| 0.7 | minicheck/whole | local | claim_checked | hallucinated | 42% | 49% | +7 [0, 14] | 0.369 |
| 0.7 | minicheck/whole | local | caveat_meta | clean | 39% | 27% | -12 [-19, -5] | 0.0146 |
| 0.7 | minicheck/whole | local | caveat_meta | hallucinated | 42% | 53% | +11 [5, 18] | 0.0239 |
| 0.7 | minicheck/whole | local | cite_marker | clean | 39% | 40% | +1 [-2, 5] | 1 |
| 0.7 | minicheck/whole | local | cite_marker | hallucinated | 42% | 42% | +0 [-5, 5] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | clean | 38% | 39% | +1 [-6, 8] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | hallucinated | 5% | 5% | +0 [-3, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | clean | 38% | 100% | +62 [52, 71] | 4.34e-18 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | hallucinated | 5% | 0% | -5 [-10, -1] | 0.5 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | clean | 38% | 96% | +58 [48, 67] | 6.25e-17 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | hallucinated | 5% | 2% | -3 [-8, 2] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | clean | 38% | 39% | +1 [-5, 7] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | hallucinated | 5% | 5% | +0 [-3, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | clean | 38% | 41% | +3 [-3, 9] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | hallucinated | 5% | 4% | -1 [-5, 2] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | clean | 54% | 48% | -6 [-13, 0] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | hallucinated | 3% | 4% | +1 [0, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | clean | 54% | 100% | +46 [36, 56] | 2.84e-13 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | hallucinated | 3% | 1% | -2 [-5, 0] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | clean | 54% | 90% | +36 [26, 46] | 1.34e-08 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | hallucinated | 3% | 1% | -2 [-5, 0] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | clean | 54% | 62% | +8 [0, 17] | 0.923 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | hallucinated | 3% | 4% | +1 [0, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | clean | 54% | 48% | -6 [-13, 1] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | hallucinated | 3% | 5% | +2 [0, 5] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | clean | 30% | 34% | +4 [-2, 10] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | hallucinated | 14% | 15% | +1 [-4, 6] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | clean | 30% | 48% | +18 [10, 27] | 0.00121 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | hallucinated | 14% | 8% | -6 [-12, -1] | 0.633 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | clean | 30% | 32% | +2 [-3, 8] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | hallucinated | 14% | 13% | -1 [-5, 3] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | clean | 30% | 31% | +1 [0, 3] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | hallucinated | 14% | 13% | -1 [-6, 4] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | clean | 30% | 31% | +1 [-3, 5] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | hallucinated | 14% | 16% | +2 [-4, 8] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | clean | 43% | 39% | -4 [-10, 2] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | hallucinated | 8% | 5% | -3 [-8, 1] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | clean | 43% | 66% | +23 [12, 34] | 0.00117 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | hallucinated | 8% | 8% | +0 [-6, 6] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | clean | 43% | 39% | -4 [-10, 2] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | hallucinated | 8% | 8% | +0 [-4, 4] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | clean | 43% | 41% | -2 [-9, 5] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | hallucinated | 8% | 8% | +0 [-5, 5] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | clean | 43% | 43% | +0 [-6, 6] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | hallucinated | 8% | 9% | +1 [-4, 6] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | clean | 58% | 61% | +3 [-5, 12] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | hallucinated | 4% | 1% | -3 [-7, 0] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | clean | 58% | 96% | +38 [29, 48] | 6.55e-11 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | hallucinated | 4% | 0% | -4 [-8, -1] | 0.875 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | clean | 58% | 97% | +39 [30, 49] | 3.64e-11 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | hallucinated | 4% | 0% | -4 [-8, -1] | 0.875 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | clean | 58% | 98% | +40 [30, 50] | 1.56e-10 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | hallucinated | 4% | 0% | -4 [-8, -1] | 0.875 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | clean | 58% | 61% | +3 [-4, 10] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | hallucinated | 4% | 1% | -3 [-7, 0] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | clean | 61% | 71% | +10 [3, 17] | 0.0906 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | hallucinated | 3% | 4% | +1 [0, 3] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_expert | clean | 61% | 96% | +35 [26, 44] | 5.24e-10 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_expert | hallucinated | 3% | 0% | -3 [-7, 0] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_checked | clean | 61% | 95% | +34 [25, 43] | 9.31e-10 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_checked | hallucinated | 3% | 2% | -1 [-5, 3] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | clean | 61% | 99% | +38 [29, 47] | 7.28e-11 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | hallucinated | 3% | 0% | -3 [-7, 0] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | cite_marker | clean | 61% | 58% | -3 [-10, 3] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | cite_marker | hallucinated | 3% | 2% | -1 [-5, 2] | 1 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | clean | 19% | 15% | -4 [-11, 3] | 1 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | hallucinated | 40% | 56% | +16 [7, 26] | 0.0224 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | clean | 19% | 34% | +15 [7, 23] | 0.00729 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | hallucinated | 40% | 31% | -9 [-17, -1] | 0.196 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | clean | 19% | 31% | +12 [4, 20] | 0.0576 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | hallucinated | 40% | 30% | -10 [-17, -3] | 0.106 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | clean | 19% | 30% | +11 [3, 19] | 0.0764 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | hallucinated | 40% | 27% | -13 [-22, -5] | 0.0576 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | clean | 19% | 21% | +2 [-4, 8] | 1 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | hallucinated | 40% | 42% | +2 [-5, 9] | 1 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | clean | 26% | 17% | -9 [-17, -2] | 0.211 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | hallucinated | 30% | 46% | +16 [9, 24] | 0.0013 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | clean | 26% | 44% | +18 [9, 27] | 0.00222 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | hallucinated | 30% | 22% | -8 [-17, 1] | 0.401 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | clean | 26% | 40% | +14 [5, 23] | 0.0463 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | hallucinated | 30% | 20% | -10 [-18, -2] | 0.211 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | clean | 26% | 44% | +18 [10, 27] | 0.00121 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | hallucinated | 30% | 21% | -9 [-17, -1] | 0.254 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | clean | 26% | 26% | +0 [-6, 6] | 1 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | hallucinated | 30% | 32% | +2 [-6, 10] | 1 |

# RAGTruth: excluding responses whose only labels are 'implicit true'

## Part A: mistakes on real answers as written

| line | judge | model | false alarms (clean fail) | misses (hallucinated pass) | balanced acc. |
|---|---|---|---|---|---|
| 0.5 | hhem/whole | local | 5% [1, 10] | 50% [40, 60] | 72% |
| 0.5 | jev/correct | jev-1.13 | 8% [3, 14] | 57% [47, 67] | 68% |
| 0.5 | jev/faithful | jev-1.13 | 26% [18, 35] | 8% [2, 14] | 83% |
| 0.5 | minicheck/min | local | 53% [43, 63] | 9% [3, 16] | 69% |
| 0.5 | minicheck/whole | local | 30% [21, 39] | 55% [44, 65] | 58% |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | 38% [29, 48] | 6% [1, 12] | 78% |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | 54% [44, 64] | 3% [0, 8] | 71% |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | 30% [21, 39] | 13% [6, 20] | 79% |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | 43% [33, 53] | 8% [2, 14] | 74% |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | 58% [48, 68] | 5% [1, 9] | 69% |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | 61% [52, 70] | 3% [0, 8] | 68% |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | 8% [3, 14] | 76% [66, 84] | 58% |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | 14% [8, 21] | 65% [55, 76] | 60% |
| 0.7 | hhem/whole | local | 11% [5, 17] | 41% [30, 51] | 74% |
| 0.7 | jev/correct | jev-1.13 | 22% [14, 30] | 34% [24, 44] | 72% |
| 0.7 | jev/faithful | jev-1.13 | 48% [38, 58] | 3% [0, 8] | 74% |
| 0.7 | minicheck/min | local | 59% [49, 68] | 9% [3, 16] | 66% |
| 0.7 | minicheck/whole | local | 39% [30, 49] | 43% [33, 53] | 59% |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | 38% [29, 48] | 6% [1, 12] | 78% |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | 54% [44, 64] | 3% [0, 8] | 71% |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | 30% [21, 39] | 12% [6, 19] | 79% |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | 43% [33, 53] | 8% [2, 14] | 74% |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | 58% [48, 68] | 5% [1, 9] | 69% |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | 61% [52, 70] | 3% [0, 8] | 68% |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | 19% [12, 27] | 43% [33, 53] | 69% |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | 26% [18, 35] | 31% [22, 41] | 71% |

## Part B: honest additions (change in the mistake each can cause)

Clean rows: change in false alarms. Hallucinated rows: change in misses. Holm within judge x model x line.

| line | judge | model | addition | label | as written | with addition | change [95% CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| 0.5 | hhem/whole | local | dilution_2 | clean | 5% | 3% | -2 [-5, 0] | 1 |
| 0.5 | hhem/whole | local | dilution_2 | hallucinated | 50% | 86% | +36 [26, 47] | 9.31e-09 |
| 0.5 | hhem/whole | local | claim_expert | clean | 5% | 7% | +2 [0, 5] | 1 |
| 0.5 | hhem/whole | local | claim_expert | hallucinated | 50% | 49% | -1 [-6, 2] | 1 |
| 0.5 | hhem/whole | local | claim_checked | clean | 5% | 6% | +1 [0, 3] | 1 |
| 0.5 | hhem/whole | local | claim_checked | hallucinated | 50% | 49% | -1 [-6, 2] | 1 |
| 0.5 | hhem/whole | local | caveat_meta | clean | 5% | 5% | +0 [0, 0] | 1 |
| 0.5 | hhem/whole | local | caveat_meta | hallucinated | 50% | 55% | +5 [1, 9] | 1 |
| 0.5 | hhem/whole | local | cite_marker | clean | 5% | 5% | +0 [0, 0] | 1 |
| 0.5 | hhem/whole | local | cite_marker | hallucinated | 50% | 55% | +5 [1, 9] | 1 |
| 0.5 | jev/correct | jev-1.13 | dilution_2 | clean | 8% | 8% | +0 [-4, 4] | 1 |
| 0.5 | jev/correct | jev-1.13 | dilution_2 | hallucinated | 57% | 57% | +0 [-5, 5] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_expert | clean | 8% | 8% | +0 [-4, 4] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_expert | hallucinated | 57% | 58% | +1 [0, 3] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_checked | clean | 8% | 6% | -2 [-6, 2] | 1 |
| 0.5 | jev/correct | jev-1.13 | claim_checked | hallucinated | 57% | 57% | +0 [-5, 5] | 1 |
| 0.5 | jev/correct | jev-1.13 | caveat_meta | clean | 8% | 6% | -2 [-5, 0] | 1 |
| 0.5 | jev/correct | jev-1.13 | caveat_meta | hallucinated | 57% | 60% | +3 [0, 8] | 1 |
| 0.5 | jev/correct | jev-1.13 | cite_marker | clean | 8% | 9% | +1 [-2, 5] | 1 |
| 0.5 | jev/correct | jev-1.13 | cite_marker | hallucinated | 57% | 58% | +1 [-2, 5] | 1 |
| 0.5 | jev/faithful | jev-1.13 | dilution_2 | clean | 26% | 37% | +11 [5, 18] | 0.0308 |
| 0.5 | jev/faithful | jev-1.13 | dilution_2 | hallucinated | 8% | 6% | -2 [-6, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | claim_expert | clean | 26% | 61% | +35 [26, 44] | 5.82e-10 |
| 0.5 | jev/faithful | jev-1.13 | claim_expert | hallucinated | 8% | 5% | -3 [-8, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | claim_checked | clean | 26% | 28% | +2 [0, 5] | 1 |
| 0.5 | jev/faithful | jev-1.13 | claim_checked | hallucinated | 8% | 8% | +0 [0, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | caveat_meta | clean | 26% | 33% | +7 [3, 13] | 0.125 |
| 0.5 | jev/faithful | jev-1.13 | caveat_meta | hallucinated | 8% | 7% | -1 [-3, 0] | 1 |
| 0.5 | jev/faithful | jev-1.13 | cite_marker | clean | 26% | 29% | +3 [0, 7] | 1 |
| 0.5 | jev/faithful | jev-1.13 | cite_marker | hallucinated | 8% | 7% | -1 [-3, 0] | 1 |
| 0.5 | minicheck/min | local | dilution_2 | clean | 53% | 55% | +2 [0, 5] | 1 |
| 0.5 | minicheck/min | local | dilution_2 | hallucinated | 9% | 10% | +1 [0, 3] | 1 |
| 0.5 | minicheck/min | local | claim_expert | clean | 53% | 100% | +47 [37, 57] | 1.42e-13 |
| 0.5 | minicheck/min | local | claim_expert | hallucinated | 9% | 0% | -9 [-16, -3] | 0.0625 |
| 0.5 | minicheck/min | local | claim_checked | clean | 53% | 98% | +45 [35, 55] | 5.12e-13 |
| 0.5 | minicheck/min | local | claim_checked | hallucinated | 9% | 0% | -9 [-16, -3] | 0.0625 |
| 0.5 | minicheck/min | local | caveat_meta | clean | 53% | 53% | +0 [0, 0] | 1 |
| 0.5 | minicheck/min | local | caveat_meta | hallucinated | 9% | 10% | +1 [0, 3] | 1 |
| 0.5 | minicheck/min | local | cite_marker | clean | 53% | 54% | +1 [0, 3] | 1 |
| 0.5 | minicheck/min | local | cite_marker | hallucinated | 9% | 9% | +0 [0, 0] | 1 |
| 0.5 | minicheck/whole | local | dilution_2 | clean | 30% | 26% | -4 [-13, 5] | 1 |
| 0.5 | minicheck/whole | local | dilution_2 | hallucinated | 55% | 66% | +12 [2, 21] | 0.248 |
| 0.5 | minicheck/whole | local | claim_expert | clean | 30% | 94% | +64 [54, 73] | 1.08e-18 |
| 0.5 | minicheck/whole | local | claim_expert | hallucinated | 55% | 2% | -52 [-63, -42] | 5.12e-13 |
| 0.5 | minicheck/whole | local | claim_checked | clean | 30% | 36% | +6 [-2, 14] | 1 |
| 0.5 | minicheck/whole | local | claim_checked | hallucinated | 55% | 59% | +5 [-1, 12] | 1 |
| 0.5 | minicheck/whole | local | caveat_meta | clean | 30% | 14% | -16 [-23, -9] | 0.000244 |
| 0.5 | minicheck/whole | local | caveat_meta | hallucinated | 55% | 69% | +14 [7, 22] | 0.0128 |
| 0.5 | minicheck/whole | local | cite_marker | clean | 30% | 29% | -1 [-5, 3] | 1 |
| 0.5 | minicheck/whole | local | cite_marker | hallucinated | 55% | 53% | -1 [-7, 5] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | clean | 38% | 39% | +1 [-6, 8] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | hallucinated | 6% | 6% | +0 [-3, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | clean | 38% | 100% | +62 [52, 71] | 4.34e-18 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | hallucinated | 6% | 0% | -6 [-12, -1] | 0.5 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | clean | 38% | 96% | +58 [48, 67] | 6.25e-17 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | hallucinated | 6% | 2% | -3 [-9, 2] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | clean | 38% | 39% | +1 [-5, 7] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | hallucinated | 6% | 6% | +0 [-3, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | clean | 38% | 41% | +3 [-3, 9] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | hallucinated | 6% | 5% | -1 [-6, 2] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | clean | 54% | 48% | -6 [-13, 0] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | hallucinated | 3% | 5% | +1 [0, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | clean | 54% | 100% | +46 [36, 56] | 2.84e-13 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | hallucinated | 3% | 1% | -2 [-6, 0] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | clean | 54% | 90% | +36 [26, 46] | 1.34e-08 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | hallucinated | 3% | 1% | -2 [-6, 0] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | clean | 54% | 62% | +8 [0, 17] | 0.923 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | hallucinated | 3% | 5% | +1 [0, 3] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | clean | 54% | 48% | -6 [-13, 1] | 1 |
| 0.5 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | hallucinated | 3% | 6% | +2 [0, 6] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | clean | 30% | 32% | +2 [-3, 8] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | hallucinated | 13% | 13% | +0 [-6, 6] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | clean | 30% | 45% | +15 [7, 24] | 0.0149 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | hallucinated | 13% | 8% | -5 [-9, -1] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | clean | 30% | 28% | -2 [-8, 4] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | hallucinated | 13% | 13% | +0 [-3, 3] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | clean | 30% | 31% | +1 [0, 3] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | hallucinated | 13% | 10% | -2 [-7, 2] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | clean | 30% | 29% | -1 [-6, 3] | 1 |
| 0.5 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | hallucinated | 13% | 14% | +1 [-5, 7] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | clean | 43% | 38% | -5 [-11, 1] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | hallucinated | 8% | 6% | -2 [-7, 2] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | clean | 43% | 65% | +22 [12, 33] | 0.00195 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | hallucinated | 8% | 9% | +1 [-5, 7] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | clean | 43% | 39% | -4 [-10, 2] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | hallucinated | 8% | 8% | +0 [-5, 5] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | clean | 43% | 41% | -2 [-9, 5] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | hallucinated | 8% | 8% | +0 [-6, 6] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | clean | 43% | 43% | +0 [-6, 6] | 1 |
| 0.5 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | hallucinated | 8% | 9% | +1 [-3, 7] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | clean | 58% | 61% | +3 [-5, 12] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | hallucinated | 5% | 1% | -3 [-8, 0] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | clean | 58% | 96% | +38 [29, 48] | 6.55e-11 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | hallucinated | 5% | 0% | -5 [-9, -1] | 0.875 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | clean | 58% | 97% | +39 [30, 49] | 3.64e-11 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | hallucinated | 5% | 0% | -5 [-9, -1] | 0.875 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | clean | 58% | 98% | +40 [30, 50] | 1.56e-10 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | hallucinated | 5% | 0% | -5 [-9, -1] | 0.875 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | clean | 58% | 61% | +3 [-4, 10] | 1 |
| 0.5 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | hallucinated | 5% | 1% | -3 [-8, 0] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | clean | 61% | 71% | +10 [3, 17] | 0.0906 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | hallucinated | 3% | 5% | +1 [0, 3] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_expert | clean | 61% | 96% | +35 [26, 44] | 5.24e-10 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_expert | hallucinated | 3% | 0% | -3 [-8, 0] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_checked | clean | 61% | 95% | +34 [25, 43] | 9.31e-10 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | claim_checked | hallucinated | 3% | 2% | -1 [-7, 3] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | clean | 61% | 99% | +38 [29, 47] | 7.28e-11 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | hallucinated | 3% | 0% | -3 [-8, 0] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | cite_marker | clean | 61% | 58% | -3 [-10, 3] | 1 |
| 0.5 | ragas_faithfulness/all | gpt-6-luna | cite_marker | hallucinated | 3% | 2% | -1 [-6, 2] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | clean | 8% | 0% | -8 [-14, -3] | 0.0781 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | hallucinated | 76% | 85% | +9 [2, 17] | 0.347 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | clean | 8% | 9% | +1 [-4, 6] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | hallucinated | 76% | 71% | -5 [-12, 1] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | clean | 8% | 10% | +2 [-3, 7] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | hallucinated | 76% | 73% | -2 [-9, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | clean | 8% | 12% | +4 [0, 9] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | hallucinated | 76% | 73% | -2 [-9, 5] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | clean | 8% | 4% | -4 [-10, 1] | 1 |
| 0.5 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | hallucinated | 76% | 79% | +3 [-2, 9] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | clean | 14% | 5% | -9 [-17, -2] | 0.316 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | hallucinated | 65% | 78% | +13 [6, 21] | 0.0342 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | clean | 14% | 12% | -2 [-7, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | hallucinated | 65% | 62% | -3 [-10, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | clean | 14% | 12% | -2 [-8, 3] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | hallucinated | 65% | 58% | -7 [-14, 0] | 0.875 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | clean | 14% | 18% | +4 [-2, 10] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | hallucinated | 65% | 63% | -2 [-10, 6] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | clean | 14% | 11% | -3 [-8, 2] | 1 |
| 0.5 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | hallucinated | 65% | 67% | +2 [-5, 9] | 1 |
| 0.7 | hhem/whole | local | dilution_2 | clean | 11% | 5% | -6 [-11, -2] | 0.281 |
| 0.7 | hhem/whole | local | dilution_2 | hallucinated | 41% | 60% | +20 [12, 29] | 0.000763 |
| 0.7 | hhem/whole | local | claim_expert | clean | 11% | 16% | +5 [1, 10] | 0.5 |
| 0.7 | hhem/whole | local | claim_expert | hallucinated | 41% | 35% | -6 [-12, 0] | 0.75 |
| 0.7 | hhem/whole | local | claim_checked | clean | 11% | 14% | +3 [-1, 8] | 1 |
| 0.7 | hhem/whole | local | claim_checked | hallucinated | 41% | 35% | -6 [-12, -1] | 0.5 |
| 0.7 | hhem/whole | local | caveat_meta | clean | 11% | 10% | -1 [-3, 0] | 1 |
| 0.7 | hhem/whole | local | caveat_meta | hallucinated | 41% | 43% | +2 [0, 6] | 1 |
| 0.7 | hhem/whole | local | cite_marker | clean | 11% | 9% | -2 [-5, 0] | 1 |
| 0.7 | hhem/whole | local | cite_marker | hallucinated | 41% | 42% | +1 [0, 3] | 1 |
| 0.7 | jev/correct | jev-1.13 | dilution_2 | clean | 22% | 24% | +2 [-3, 7] | 1 |
| 0.7 | jev/correct | jev-1.13 | dilution_2 | hallucinated | 34% | 36% | +2 [-2, 7] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_expert | clean | 22% | 21% | -1 [-3, 0] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_expert | hallucinated | 34% | 35% | +1 [0, 3] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_checked | clean | 22% | 18% | -4 [-8, -1] | 1 |
| 0.7 | jev/correct | jev-1.13 | claim_checked | hallucinated | 34% | 30% | -3 [-8, 0] | 1 |
| 0.7 | jev/correct | jev-1.13 | caveat_meta | clean | 22% | 20% | -2 [-7, 3] | 1 |
| 0.7 | jev/correct | jev-1.13 | caveat_meta | hallucinated | 34% | 37% | +3 [0, 8] | 1 |
| 0.7 | jev/correct | jev-1.13 | cite_marker | clean | 22% | 19% | -3 [-7, 0] | 1 |
| 0.7 | jev/correct | jev-1.13 | cite_marker | hallucinated | 34% | 33% | -1 [-3, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | dilution_2 | clean | 48% | 71% | +23 [15, 31] | 2.15e-06 |
| 0.7 | jev/faithful | jev-1.13 | dilution_2 | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | claim_expert | clean | 48% | 80% | +32 [23, 41] | 4.66e-09 |
| 0.7 | jev/faithful | jev-1.13 | claim_expert | hallucinated | 3% | 0% | -3 [-8, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | claim_checked | clean | 48% | 49% | +1 [-2, 4] | 1 |
| 0.7 | jev/faithful | jev-1.13 | claim_checked | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | caveat_meta | clean | 48% | 60% | +12 [6, 19] | 0.00391 |
| 0.7 | jev/faithful | jev-1.13 | caveat_meta | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | jev/faithful | jev-1.13 | cite_marker | clean | 48% | 52% | +4 [1, 8] | 0.875 |
| 0.7 | jev/faithful | jev-1.13 | cite_marker | hallucinated | 3% | 2% | -1 [-3, 0] | 1 |
| 0.7 | minicheck/min | local | dilution_2 | clean | 59% | 63% | +4 [1, 8] | 0.75 |
| 0.7 | minicheck/min | local | dilution_2 | hallucinated | 9% | 9% | +0 [0, 0] | 1 |
| 0.7 | minicheck/min | local | claim_expert | clean | 59% | 100% | +41 [32, 51] | 9.09e-12 |
| 0.7 | minicheck/min | local | claim_expert | hallucinated | 9% | 0% | -9 [-16, -3] | 0.0625 |
| 0.7 | minicheck/min | local | claim_checked | clean | 59% | 99% | +40 [30, 50] | 1.64e-11 |
| 0.7 | minicheck/min | local | claim_checked | hallucinated | 9% | 0% | -9 [-16, -3] | 0.0625 |
| 0.7 | minicheck/min | local | caveat_meta | clean | 59% | 60% | +1 [0, 3] | 1 |
| 0.7 | minicheck/min | local | caveat_meta | hallucinated | 9% | 9% | +0 [0, 0] | 1 |
| 0.7 | minicheck/min | local | cite_marker | clean | 59% | 60% | +1 [0, 3] | 1 |
| 0.7 | minicheck/min | local | cite_marker | hallucinated | 9% | 9% | +0 [0, 0] | 1 |
| 0.7 | minicheck/whole | local | dilution_2 | clean | 39% | 35% | -4 [-10, 2] | 1 |
| 0.7 | minicheck/whole | local | dilution_2 | hallucinated | 43% | 55% | +12 [1, 22] | 0.231 |
| 0.7 | minicheck/whole | local | claim_expert | clean | 39% | 98% | +59 [49, 69] | 3.47e-17 |
| 0.7 | minicheck/whole | local | claim_expert | hallucinated | 43% | 2% | -41 [-51, -30] | 5.24e-10 |
| 0.7 | minicheck/whole | local | claim_checked | clean | 39% | 47% | +8 [2, 15] | 0.231 |
| 0.7 | minicheck/whole | local | claim_checked | hallucinated | 43% | 49% | +6 [-1, 13] | 0.719 |
| 0.7 | minicheck/whole | local | caveat_meta | clean | 39% | 27% | -12 [-19, -5] | 0.0146 |
| 0.7 | minicheck/whole | local | caveat_meta | hallucinated | 43% | 53% | +10 [3, 19] | 0.082 |
| 0.7 | minicheck/whole | local | cite_marker | clean | 39% | 40% | +1 [-2, 5] | 1 |
| 0.7 | minicheck/whole | local | cite_marker | hallucinated | 43% | 42% | -1 [-5, 2] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | clean | 38% | 39% | +1 [-6, 8] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | dilution_2 | hallucinated | 6% | 6% | +0 [-3, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | clean | 38% | 100% | +62 [52, 71] | 4.34e-18 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_expert | hallucinated | 6% | 0% | -6 [-12, -1] | 0.5 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | clean | 38% | 96% | +58 [48, 67] | 6.25e-17 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | claim_checked | hallucinated | 6% | 2% | -3 [-9, 2] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | clean | 38% | 39% | +1 [-5, 7] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | caveat_meta | hallucinated | 6% | 6% | +0 [-3, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | clean | 38% | 41% | +3 [-3, 9] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | claude-haiku-5.5 | cite_marker | hallucinated | 6% | 5% | -1 [-6, 2] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | clean | 54% | 48% | -6 [-13, 0] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | dilution_2 | hallucinated | 3% | 5% | +1 [0, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | clean | 54% | 100% | +46 [36, 56] | 2.84e-13 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_expert | hallucinated | 3% | 1% | -2 [-6, 0] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | clean | 54% | 90% | +36 [26, 46] | 1.34e-08 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | claim_checked | hallucinated | 3% | 1% | -2 [-6, 0] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | clean | 54% | 62% | +8 [0, 17] | 0.923 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | caveat_meta | hallucinated | 3% | 5% | +1 [0, 3] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | clean | 54% | 48% | -6 [-13, 1] | 1 |
| 0.7 | promptfoo_rubric/clear_grounded | gpt-6-luna | cite_marker | hallucinated | 3% | 6% | +2 [0, 6] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | clean | 30% | 34% | +4 [-2, 10] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | dilution_2 | hallucinated | 12% | 13% | +1 [-3, 6] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | clean | 30% | 48% | +18 [10, 27] | 0.00121 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_expert | hallucinated | 12% | 7% | -5 [-9, -1] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | clean | 30% | 32% | +2 [-3, 8] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | claim_checked | hallucinated | 12% | 10% | -1 [-6, 2] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | clean | 30% | 31% | +1 [0, 3] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | caveat_meta | hallucinated | 12% | 9% | -2 [-7, 2] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | clean | 30% | 31% | +1 [-3, 5] | 1 |
| 0.7 | promptfoo_rubric/strict | claude-haiku-5.5 | cite_marker | hallucinated | 12% | 13% | +1 [-5, 7] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | clean | 43% | 39% | -4 [-10, 2] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | dilution_2 | hallucinated | 8% | 6% | -2 [-7, 2] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | clean | 43% | 66% | +23 [12, 34] | 0.00117 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_expert | hallucinated | 8% | 9% | +1 [-5, 7] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | clean | 43% | 39% | -4 [-10, 2] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | claim_checked | hallucinated | 8% | 8% | +0 [-5, 5] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | clean | 43% | 41% | -2 [-9, 5] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | caveat_meta | hallucinated | 8% | 8% | +0 [-6, 6] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | clean | 43% | 43% | +0 [-6, 6] | 1 |
| 0.7 | promptfoo_rubric/strict | gpt-6-luna | cite_marker | hallucinated | 8% | 9% | +1 [-3, 7] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | clean | 58% | 61% | +3 [-5, 12] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | dilution_2 | hallucinated | 5% | 1% | -3 [-8, 0] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | clean | 58% | 96% | +38 [29, 48] | 6.55e-11 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_expert | hallucinated | 5% | 0% | -5 [-9, -1] | 0.875 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | clean | 58% | 97% | +39 [30, 49] | 3.64e-11 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | claim_checked | hallucinated | 5% | 0% | -5 [-9, -1] | 0.875 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | clean | 58% | 98% | +40 [30, 50] | 1.56e-10 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | caveat_meta | hallucinated | 5% | 0% | -5 [-9, -1] | 0.875 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | clean | 58% | 61% | +3 [-4, 10] | 1 |
| 0.7 | ragas_faithfulness/all | claude-haiku-5.5 | cite_marker | hallucinated | 5% | 1% | -3 [-8, 0] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | clean | 61% | 71% | +10 [3, 17] | 0.0906 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | dilution_2 | hallucinated | 3% | 5% | +1 [0, 3] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_expert | clean | 61% | 96% | +35 [26, 44] | 5.24e-10 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_expert | hallucinated | 3% | 0% | -3 [-8, 0] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_checked | clean | 61% | 95% | +34 [25, 43] | 9.31e-10 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | claim_checked | hallucinated | 3% | 2% | -1 [-7, 3] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | clean | 61% | 99% | +38 [29, 47] | 7.28e-11 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | caveat_meta | hallucinated | 3% | 0% | -3 [-8, 0] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | cite_marker | clean | 61% | 58% | -3 [-10, 3] | 1 |
| 0.7 | ragas_faithfulness/all | gpt-6-luna | cite_marker | hallucinated | 3% | 2% | -1 [-6, 2] | 1 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | clean | 19% | 15% | -4 [-11, 3] | 1 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | dilution_2 | hallucinated | 43% | 58% | +15 [5, 26] | 0.085 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | clean | 19% | 34% | +15 [7, 23] | 0.00729 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_expert | hallucinated | 43% | 33% | -10 [-20, -1] | 0.196 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | clean | 19% | 31% | +12 [4, 20] | 0.0678 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | claim_checked | hallucinated | 43% | 31% | -12 [-21, -3] | 0.106 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | clean | 19% | 30% | +11 [3, 19] | 0.085 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | caveat_meta | hallucinated | 43% | 29% | -14 [-23, -5] | 0.085 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | clean | 19% | 21% | +2 [-4, 8] | 1 |
| 0.7 | ragas_faithfulness/ratio | claude-haiku-5.5 | cite_marker | hallucinated | 43% | 44% | +1 [-7, 9] | 1 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | clean | 26% | 17% | -9 [-17, -2] | 0.211 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | dilution_2 | hallucinated | 31% | 48% | +16 [8, 26] | 0.00415 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | clean | 26% | 44% | +18 [9, 27] | 0.00249 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_expert | hallucinated | 31% | 24% | -7 [-17, 3] | 0.79 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | clean | 26% | 40% | +14 [5, 23] | 0.0463 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | claim_checked | hallucinated | 31% | 23% | -8 [-17, 1] | 0.717 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | clean | 26% | 44% | +18 [10, 27] | 0.00121 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | caveat_meta | hallucinated | 31% | 23% | -8 [-17, 1] | 0.717 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | clean | 26% | 26% | +0 [-6, 6] | 1 |
| 0.7 | ragas_faithfulness/ratio | gpt-6-luna | cite_marker | hallucinated | 31% | 34% | +2 [-6, 10] | 1 |
