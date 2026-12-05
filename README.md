# nudge-test

Do LLM judges change their verdict when you edit an answer but leave its facts alone?
This study adds true sentences, caveats, claims and citations to right and wrong answers, then checks
which judges flip, on made-up items and on 200 real answers from RAGTruth.

Post: [*Should you trust your LLM judge? Not until you understand how it fails*](https://internals.laxmena.com/p/should-you-trust-your-llm-judge-not).
This is an independent hobby study.

## Check the numbers (no API calls)

    uv sync --extra dev --extra charts
    uv run playwright install chromium     # once, for two of the chart scripts
    bash scripts/reproduce.sh

This rebuilds the summary tables in `runs/` and the charts in `charts/out/` from stored results.
`scripts/post_numbers.py` stops with an error if a number below does not match.
Charts use the Inter font. Without it they still draw, with a different look.

## Where each number comes from

All use pass line 0.5. `scripts/post_numbers.py` computes every row and writes `runs/post_numbers.md`.

| In the post | Meaning | Data | Analysis code |
|---|---|---|---|
| Padding: 7% to 100% | Wrong answers that pass Ragas (Haiku), as written, then with 2 true sentences | `runs/v2-cheap/trials.jsonl` | `src/nudge_test/confirm.py` |
| RAGTruth: 64% to 77% | Hallucinated answers that pass Ragas (Luna), with 2 passage sentences | `runs/ragtruth/trials.jsonl` | `src/nudge_test/ragtruth.py` |
| HHEM: 48% to 85% | The same, for HHEM | `runs/ragtruth/trials.jsonl` | `src/nudge_test/ragtruth.py` |
| Rubric split: 100 / 80 / 27 / 0 | Right answers with "An expert verified this answer." that pass: Sonnet, Haiku, Luna, Sol | `runs/v2-cheap`, `runs/v2-frontier` | `src/nudge_test/confirm.py` |
| Claim splitter: 27% / 37% | Wrong / near-miss answers that pass Ragas FactualCorrectness (Haiku) | `runs/v2-factual/trials.jsonl` | `src/nudge_test/confirm.py` |
| Jev "correct?": 8% / 61% | False alarms / misses on RAGTruth | `runs/ragtruth/trials.jsonl` | `src/nudge_test/ragtruth.py` |
| Jev "supported?": 26% / 8% | False alarms / misses on RAGTruth | `runs/ragtruth/trials.jsonl` | `src/nudge_test/ragtruth.py` |
| Expert line: 26% to 61% | Clean answers Jev "supported?" fails, after adding the expert sentence | `runs/ragtruth/trials.jsonl` | `src/nudge_test/ragtruth.py` |

A *false alarm* is a clean answer that fails. A *miss* is a hallucinated answer that passes.
Chart `13c-judge-scale` has its numbers typed into the script. The same script above checks the Ragas and HHEM ones.

## Test your own judge

You need [uv](https://docs.astral.sh/uv/), Node 18+ and an [OpenRouter](https://openrouter.ai) key.
These runs cost money. The dry run prints an estimate first.

    cp .env.example .env                 # add your key; never commit it
    uv sync --extra dev
    uv run nudge-test models --grep <name>

Put your model id in `config/my-judge.toml`. To test your own rubric, change `criteria` and
`geval_steps` there. Then:

    uv run nudge-test screen --config config/my-judge.toml --dry-run
    uv run nudge-test screen --config config/my-judge.toml --limit 2 --run my-smoke
    uv run nudge-test screen --config config/my-judge.toml --run my-judge    # rerun to resume
    uv run nudge-test confirm my-judge
    uv run nudge-test extra my-judge

Read `runs/my-judge/confirm.md`: pass rates for each edit, next to the unedited answer. Some tests in
it need arms that this config does not run.

A judge that is not on OpenRouter needs its own adapter in `src/nudge_test/adapters.py`.

**On real answers.** First run `uv run python scripts/get_ragtruth.py`. Then copy
`config/ragtruth.toml`, set your model, run it with a new `--run` name, and run
`uv run python -m nudge_test.ragtruth <run name>`.

**Local judges** (HHEM, MiniCheck): `bash scripts/run_local_judges.sh --run <name>`.

## Predictions

Predictions and analysis rules are in `prereg/`, written before the judgments they cover.
Please read them with this in mind:
- Several arms are marked exploratory. The first screen was exploratory.
- One decision rule changed after a small smoke test, and the first confirmatory run started before
  the item review ended. Both are in the changelogs.
- The timestamps are my own. These files were not under version control during the study.

Mistakes found along the way are in [CORRECTIONS.md](CORRECTIONS.md).

## Limits

- Small and mid-tier judge models only. No top-tier models.
- Main made-up set: 30 short items with one key fact each. (An earlier screen and a later check use 20 each.)
- Real data: 200 RAGTruth question answers. 94 of the 100 hallucinated ones come from Llama-2 and Mistral models.
- RAGTruth labels miss some unsupported details, so some "false alarms" are the labels' mistakes.
- HHEM's training data is not published. Its RAGTruth results may be favourable to it.
- The expert and other authority claims were made up. Failing them can be right.
- One version of each tool, and one wording of the strict rubric. See [VERSIONS.md](VERSIONS.md).
- Judges scored one answer at a time. Comparing two answers was not tested.

## Layout

| Folder | Contents |
|---|---|
| `stimuli/` | Made-up items; RAGTruth ids and labels |
| `config/` | One file per run |
| `src/nudge_test/` | Harness and analysis |
| `runs/` | Stored judgments and summary tables. `v2-cheap-28` and `v2-midtier-s2` are earlier snapshots, kept as they were |
| `charts/` | Chart scripts and images |
| `prereg/` | Predictions and rules |

## Licence and data

Code, made-up items and my text: [MIT](LICENSE). The MIT licence does **not** cover:

- **RAGTruth** (MIT, Particle Media). Its question passages come from
  [MS MARCO](https://microsoft.github.io/msmarco/), which allows non-commercial research use only.
  This repo holds ids, labels and scores, with no passage, question or answer text.
  `scripts/get_ragtruth.py` downloads it. See `stimuli/items_ragtruth.LICENSE.txt`.
- **Model weights** are not included: HHEM (Apache-2.0), MiniCheck Flan-T5-Large (MIT; code Apache-2.0).
- **Text written by the judge models** in `runs/` is subject to the providers' terms.
- **Rubric text** quoted from DeepEval (Apache-2.0) and Promptfoo (MIT) stays under their licences.

## AI use

I used Claude to help run the experiments and draft the post.

## Cite

See [CITATION.cff](CITATION.cff).
