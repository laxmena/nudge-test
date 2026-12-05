#!/usr/bin/env bash
# Regenerate every summary table and chart from stored results. Calls no model API.
#   uv sync --extra dev --extra charts && uv run playwright install chromium   # once
#   bash scripts/reproduce.sh
set -euo pipefail
cd "$(dirname "$0")/.."
unset OPENROUTER_API_KEY || true
export DEEPEVAL_TELEMETRY_OPT_OUT=YES
py() { uv run --extra charts python "$@"; }

for run in screen-v1 v2-decision ragtruth; do py -m nudge_test.cli report "$run" >/dev/null; done
for run in v2-cheap v2-frontier; do
  py -m nudge_test.cli confirm "$run" >/dev/null
  py -m nudge_test.cli extra "$run" >/dev/null
done
py -m nudge_test.ragtruth ragtruth >/dev/null
py -m nudge_test.quirks v3-quirks >/dev/null
py scripts/post_numbers.py
for chart in make_charts make_example_grid make_ragas_explainer make_ragas_blocks make_judge_cards make_judge_card_scale; do
  echo "chart: $chart"; py "charts/$chart.py" >/dev/null
done
echo "Done. Tables are in runs/, charts in charts/out/."
