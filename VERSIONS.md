# Versions used

`uv.lock` pins every Python package. Python 3.12.

| Tool or model | Version used |
|---|---|
| Ragas (faithfulness, FactualCorrectness) | 0.4.4 |
| DeepEval (G-Eval) | 4.3.6 |
| Promptfoo (llm-rubric, factuality) | 0.126.0, run through `npx` (Node 18+) |
| Judge models, via OpenRouter | `anthropic/claude-haiku-5.5`, `openai/gpt-6-luna`, `anthropic/claude-sonnet-5.5`, `openai/gpt-6.1-sol` |
| Jev | `typesafe/jev-1.13` (snapshot `typesafe/jev-1.13-20260917`) |
| HHEM-2.1-open | `vectara/hallucination_evaluation_model`, revision `de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8` |
| MiniCheck | `lytang/MiniCheck-Flan-T5-Large`, revision `96eafd01cee2d16cf81aaa2fb226b14f422a37b3`; code at `b58b9fa69acbd1015ec970fa65dd752413a053d2` |
| RAGTruth | commit `c103204b9ce28d6bbad859304bf30de72b8ed8fe` |

Notes:
- OpenRouter model ids are names, not frozen snapshots. A provider can change what is behind them.
- The run files record tool versions and model ids. They do not record the HHEM or MiniCheck model
  revision, or the local packages. Those revisions come from the local download cache.
- `scripts/run_local_judges.sh` pins transformers, accelerate, sentencepiece and nltk to versions found
  in that cache. The torch version was not recorded.
