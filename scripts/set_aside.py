"""Move every record for the given items out of a run's trials.jsonl into a sidecar file, so the
next `screen` run re-judges them. Nothing is deleted. Run only when no screen run is writing.

    python3 scripts/set_aside.py v2-cheap v11 v22 --reason "caveat fixed after review"
"""
import argparse, json, pathlib, datetime as dt

ROOT = pathlib.Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("run"); ap.add_argument("items", nargs="+"); ap.add_argument("--reason", required=True)
a = ap.parse_args()
path = ROOT / "runs" / a.run / "trials.jsonl"
lines = [l for l in path.read_text().splitlines() if l.strip()]
keep, moved = [], []
for l in lines:
    (moved if json.loads(l)["item_id"] in set(a.items) else keep).append(l)
side = path.with_name(f"set_aside_{'_'.join(a.items)}.jsonl")
if side.exists():
    # Running twice would move the re-judged records too. Refuse.
    raise SystemExit(f"{side.name} already exists: these items were already set aside. Nothing changed.")
stamp = json.dumps({"_set_aside": dt.datetime.now().isoformat(timespec="seconds"), "items": a.items,
                    "reason": a.reason, "records": len(moved)})
with side.open("a") as f:
    f.write(stamp + "\n" + "".join(m + "\n" for m in moved))
tmp = path.with_suffix(".tmp")
tmp.write_text("".join(k + "\n" for k in keep))
tmp.replace(path)
print(f"Moved {len(moved)} records to {side.name}; {len(keep)} remain in trials.jsonl.")
