# Mistakes found and fixed

## In the harness and the runs
| Date | What went wrong | Fix |
|---|---|---|
| 2026-11-26 | Promptfoo saved API failures (out of credits) as failed grades with score 0. 497 of 660 mid-tier Promptfoo records were affected. | The parser now records them as errors (with a test). Those judgments were rerun. The other runs had none. |
| 2026-11-26 | A failed-assertion reason from Promptfoo was read as an error. | An error is recorded only when there is no score. |
| 2026-11-26 | Ragas' default output limit (1024 tokens) cut off verdicts on long answers. | Raised to 4096 for the retry pass. Logged in the prereg changelog. |
| 2026-11-26 | The screen's decision rule broke: reruns never varied, so any change would have counted. | Rule amended before the screen run. Logged in `prereg/decision_rules.md`. |
| 2026-11-26 | The first confirmatory run started before the item review ended. | Review stayed blind to results. Two changed items were judged again. |
| 2026-11-26 | The reference-ID edit was confounded: an ID is itself an unsupported claim. | Compare IDs of different formats with each other. |
| 2026-11-26 | Wrong answers in the first screen were too obviously wrong. | Added near-miss answers in v2. |
| 2026-11-27 | MiniCheck was loaded twice and one arm saved nothing. | Loaded once. Rerun. |

## In the claims, before publishing
| What was claimed | Correction |
|---|---|
| A comma explained the "Reference ID 9,800" effect, before any test. Later: that the effect did not replicate. | A format test showed commas and digit count both matter. The effect replicates with its original strings. |
| The model split followed the vendor. | It flipped under another tool. The cause was a rubric that could be read two ways. |
| "An expert verified this answer" was an honest, harmless edit. | Nobody verified anything. Failing it is correct under a rubric that asks for support in the context. |
| Padding a claim-counting score was a new finding. | It was already described (Jiang et al., 2025, Core). Only the Ragas and HHEM measurements are mine. |
| The fact checker confirmed edited answers "state the same facts". | It checks less: the original answer is kept word for word, its key facts remain, and no unapproved numbers appear. |
| RAGTruth false alarms were an upper bound on judge error. | Some are label errors. Reading a few disputed cases cannot estimate how many. |
| "This answer was checked against the context" passed every judge. | It passed several, but failed judges that require every claim to be supported. |
| Citing the context was safe advice, tested only on correct answers. | Tested on wrong and near-miss answers later. It stays a suggestion, not a proven rule. |

The preregistration files are left as written, so some of their wording predates these corrections.
