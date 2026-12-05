#!/usr/bin/env bash
# Run the local decision-model judges (HHEM-2.1-open, MiniCheck Flan-T5-Large) without changing the
# project's dependencies: `uv run --with` adds these packages for this command only.
# Usage: scripts/run_local_judges.sh --dry-run        |   scripts/run_local_judges.sh --run v2-decision
set -euo pipefail
cd "$(dirname "$0")/.."
exec uv run \
  --with "torch>=2.3" \
  --with "transformers==4.49.0" \
  --with "accelerate==1.16.0" \
  --with "sentencepiece==0.2.3" \
  --with "nltk==3.10.4" \
  --with "minicheck @ git+https://github.com/Liyan06/MiniCheck.git@b58b9fa69acbd1015ec970fa65dd752413a053d2" \
  nudge-test screen --config config/v2-local.toml "$@"
