"""Repair a run whose Promptfoo records include grader API failures saved as score-0 verdicts
(fixed in adapters.parse_promptfoo on 2026-11-26). Rewrites trials.jsonl so those records carry an
`error`; `screen --retry-errors` then re-judges exactly them. A backup copy is written first.
Run only when no screen run is writing to this run folder.

    uv run python scripts/mark_api_errors.py v2-frontier
"""
import json, pathlib, shutil, sys, datetime as dt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from nudge_test.adapters import is_api_error  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
path = ROOT / "runs" / sys.argv[1] / "trials.jsonl"
backup = path.with_name(f"trials.before_api_error_fix.{dt.datetime.now():%Y%m%d-%H%M%S}.jsonl")
shutil.copy2(path, backup)
out, fixed = [], 0
for line in path.read_text().splitlines():
    if not line.strip():
        continue
    r = json.loads(line)
    if r.get("tool") == "promptfoo_rubric" and r.get("error") is None and is_api_error(r.get("reason")):
        r["error"], r["score"], r["pass_flag"] = r["reason"][:500], None, None
        r["reason"] = None
        fixed += 1
    out.append(json.dumps(r, ensure_ascii=False))
tmp = path.with_suffix(".tmp")
tmp.write_text("\n".join(out) + "\n")
tmp.replace(path)
print(f"Marked {fixed} records as errors. Backup: {backup.name}")
