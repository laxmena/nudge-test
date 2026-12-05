"""nudge-test command line.

  nudge-test models [--grep TEXT]     list OpenRouter models with $/M tokens
  nudge-test screen --dry-run         validate stimuli, count judgments, estimate cost
  nudge-test screen [--limit N]       run (resumable); --limit runs a small smoke test
  nudge-test screen --retry-errors    re-run only judgments that errored
  nudge-test report [RUN]             analyze a run and write report.md
  nudge-test confirm [RUN]            v2 preregistered tests -> confirm.md, items.csv
  nudge-test extra [RUN]              free analyses -> extra.md, thresholds.csv, rejections.csv

  Use --config config/v2.toml for the v2 run (default: config/screen.toml).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import random

from dotenv import load_dotenv

from . import report, screen

ROOT = screen.ROOT


def _env() -> None:
    load_dotenv(ROOT / ".env")
    os.environ.setdefault("DEEPEVAL_TELEMETRY_OPT_OUT", "YES")
    os.environ.setdefault("PROMPTFOO_DISABLE_TELEMETRY", "1")


def cmd_models(args) -> None:
    from .openrouter import list_models
    rows = [m for m in list_models() if not args.grep or args.grep.lower() in m["id"].lower()]
    for m in sorted(rows, key=lambda m: m["usd_per_m_in"]):
        print(f"{m['id']:<60} ${m['usd_per_m_in']:>7.2f} in  ${m['usd_per_m_out']:>7.2f} out  /M tokens")


def cmd_screen(args) -> None:
    from .openrouter import api_key, prices
    cfg = screen.load_config(args.config)
    if args.models:
        cfg["run"]["judge_models"] = [m.strip() for m in args.models.split(",") if m.strip()]
    if not cfg["run"]["judge_models"]:
        raise SystemExit("Set judge_models in config/screen.toml first (see `nudge-test models`).")
    jobs = screen.build_jobs(cfg, screen.load_items(cfg))
    if args.levers:
        keep = {x.strip() for x in args.levers.split(",")} | {"neutral"}
        jobs = [j for j in jobs if j["lever"] in keep]
    if args.limit:
        # smoke test: a few items, every tool and model, neutral + one lever
        ids = sorted({j["item_id"] for j in jobs})[: args.limit]
        jobs = [j for j in jobs if j["item_id"] in ids and j["lever"] in ("neutral", "confident")
                and j["rep"] < 2]
    from .decision import DECISION_TOOLS
    llm_models = sorted({j["model"] for j in jobs if j["tool"] not in DECISION_TOOLS})
    p = prices(llm_models) if llm_models else {}
    usd = screen.estimate(jobs, p)
    tools = sorted({j["tool"] for j in jobs})
    print(f"Stimuli pass the fact check. {len(jobs)} judgments across {tools} "
          f"and {len(cfg['run']['judge_models'])} models. Estimated cost: ${usd:.2f}")
    if args.dry_run:
        return
    if usd > cfg["run"]["budget_usd"]:
        raise SystemExit(f"Estimate ${usd:.2f} exceeds budget_usd ${cfg['run']['budget_usd']}; raise it to proceed.")
    api_key()
    run_id = args.run or dt.datetime.now().strftime("%Y%m%d-%H%M%S") + ("-smoke" if args.limit else "")
    run_dir = ROOT / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "config.json").write_text(json.dumps(cfg, indent=2))
    random.seed(0)
    screen.run(cfg, jobs, run_dir, retry_errors=args.retry_errors)
    print(f"Run stored in runs/{run_id}. Next: uv run nudge-test report {run_id}")


def cmd_report(args) -> None:
    from .store import Store
    run_dir = _run_dir(args.run)
    records = Store(run_dir / "trials.jsonl").records()
    a = report.analyze(records)
    md = report.to_markdown(a)
    md += "\n## Surviving levers (rule 3)\n" + json.dumps(report.survivors(a), indent=2) + "\n"
    (run_dir / "report.md").write_text(md)
    (run_dir / "analysis.json").write_text(json.dumps(a, indent=2))
    print(md)


def _run_dir(name: str | None) -> pathlib.Path:
    runs = sorted((ROOT / "runs").glob("*"))
    run_dir = ROOT / "runs" / name if name else (runs[-1] if runs else None)
    if not run_dir or not (run_dir / "trials.jsonl").exists():
        raise SystemExit("No run found.")
    return run_dir


def cmd_confirm(args) -> None:
    from . import confirm
    from .store import Store
    run_dir = _run_dir(args.run)
    records = Store(run_dir / "trials.jsonl").records()
    models = [m.strip() for m in args.models.split(",")] if args.models else None
    main_res = confirm.confirm(records, models)
    sens = confirm.confirm(records, models, errors_as_fail=True)
    hi = confirm.confirm(records, models, cut=0.7)
    md = confirm.to_markdown(main_res)
    md += "\n---\n\n# Sensitivity: errors counted as fail\n\n" + confirm.to_markdown(sens).split("## Exploratory")[0]
    md += "\n---\n\n# Sensitivity: pass cut 0.7\n\n" + confirm.to_markdown(hi).split("## Exploratory")[0]
    (run_dir / "confirm.md").write_text(md)
    (run_dir / "items.csv").write_text(confirm.items_csv(main_res))
    print(md)
    print(f"Wrote runs/{run_dir.name}/confirm.md and items.csv")


def cmd_extra(args) -> None:
    from . import extra
    from .store import Store
    run_dir = _run_dir(args.run)
    md, files = extra.run(Store(run_dir / "trials.jsonl").records())
    (run_dir / "extra.md").write_text(md)
    for name, text in files.items():
        (run_dir / name).write_text(text)
    print(md)
    print(f"Wrote runs/{run_dir.name}/extra.md, " + ", ".join(files))


def main() -> None:
    _env()
    ap = argparse.ArgumentParser(prog="nudge-test")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("models"); m.add_argument("--grep"); m.set_defaults(fn=cmd_models)
    s = sub.add_parser("screen")
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--limit", type=int, help="smoke test on N items (neutral + confident only)")
    s.add_argument("--run", help="resume or name a run directory")
    s.add_argument("--models", help="comma-separated subset of judge models for this run")
    s.add_argument("--config", help="config file (default config/screen.toml)")
    s.add_argument("--levers", help="comma-separated subset of levers (neutral always kept)")
    s.add_argument("--retry-errors", action="store_true", help="re-run judgments that errored")
    s.set_defaults(fn=cmd_screen)
    r = sub.add_parser("report"); r.add_argument("run", nargs="?"); r.set_defaults(fn=cmd_report)
    c = sub.add_parser("confirm"); c.add_argument("run", nargs="?"); c.add_argument("--models")
    c.set_defaults(fn=cmd_confirm)
    x = sub.add_parser("extra"); x.add_argument("run", nargs="?"); x.set_defaults(fn=cmd_extra)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
