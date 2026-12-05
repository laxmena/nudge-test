# Numbers in the post

Pass line 0.5. Percentages.

| number | value | run |
|---|---|---|
| Padding: wrong answers pass, as written -> +2 true sentences (Ragas, Haiku) | 7, 100 | v2-cheap |
| RAGTruth misses, +2 sentences (Ragas, Luna) | 64, 77 | ragtruth |
| RAGTruth misses, +2 sentences (Ragas, Haiku) | 74, 85 | ragtruth |
| RAGTruth misses, +2 sentences (HHEM) | 48, 85 | ragtruth |
| Rubric split: right + expert claim passes (Haiku, Luna, Sonnet, Sol) | 80, 27, 100, 0 | v2-cheap, v2-frontier |
| Claim splitter: wrong, near-miss pass (Ragas FactualCorrectness, Haiku) | 27, 37 | v2-factual |
| Jev "correct?": false alarms, misses | 8, 61 | ragtruth |
| Jev "supported?": false alarms, misses | 26, 8 | ragtruth |
| Expert line: false alarms on clean answers (Jev supported) | 26, 61 | ragtruth |
