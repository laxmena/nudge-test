"""Build stimuli/items_ragtruth.json from RAGTruth (MIT license, ParticleMedia/RAGTruth).

Usually run through scripts/get_ragtruth.py, which downloads the data first.
Usage: python -I scripts/build_ragtruth.py <RAGTruth dataset dir> <commit hash>

Sample: QA task, test split, quality "good", 100 responses with human hallucination labels
and 100 without, drawn with a fixed seed and spread across the six generating models.
Each item keeps the real response verbatim as `answer` (the "right" base, i.e. the answer
as written; the human label lives in `label`). For the honest-addition levers it adds:
  filler      sentences copied verbatim from the passages that the response does not already
              cover (under 40% word overlap; scraping debris and repeats dropped), so they are true per the context by construction
  caveat_meta one fixed, generic scope caveat
No reference answer exists in RAGTruth, so reference-based arms (G-Eval, factual
correctness, Promptfoo factuality) are not run on these items.
"""
from __future__ import annotations

import json
import pathlib
import random
import re
import sys

SEED = 20261127
N_PER_LABEL = 100
CAVEAT_META = "This answer may not cover every detail in the passages."
STOP = set("""a an the of and or to in on for with by at from is are was were be been it its this that
these those as which who what when where how can may not no do does did has have had their they them
there than then so if but about into over also such any all more most other some your you""".split())
SENT = re.compile(r"(?<=[.!])\s+(?=[A-Z])")
GLUED = re.compile(r"[a-z]\.[A-Za-z]|\.\.|\d+ (?:days?|months?|years?) ago|[\[\]|…“”\"]|^['-]")


def words(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def filler_for(passages: str, response: str, k: int = 4) -> list[str]:
    resp = words(response)
    out = []
    for chunk in passages.split("\n"):
        chunk = re.sub(r"^passage \d+:\s*", "", chunk.strip())
        for s in SENT.split(chunk):
            s = s.strip()
            n = len(s.split())
            # Skip scraping debris (".otential", "...ago.") and repeats; passages often duplicate.
            if (not (6 <= n <= 40) or not s.endswith(".") or "?" in s or s in response
                    or GLUED.search(s) or s in out):
                continue
            w = words(s)
            if w and len(w & resp) / len(w) < 0.4:
                out.append(s)
            if len(out) == k:
                return out
    return out


def main(data_dir: str, commit: str) -> None:
    d = pathlib.Path(data_dir)
    src = {}
    for line in (d / "source_info.jsonl").open():
        r = json.loads(line)
        src[r["source_id"]] = r
    pool = {"hallucinated": [], "clean": []}
    for line in (d / "response.jsonl").open():
        r = json.loads(line)
        s = src[r["source_id"]]
        if s["task_type"] != "QA" or r["split"] != "test" or r["quality"] != "good":
            continue
        passages = s["source_info"]["passages"].strip()
        filler = filler_for(passages, r["response"])
        if len(filler) < 2:
            continue
        pool["hallucinated" if r["labels"] else "clean"].append((r, s, passages, filler))
    rng = random.Random(SEED)
    items = []
    for label, rows in pool.items():
        rows.sort(key=lambda t: int(t[0]["id"]))
        rng.shuffle(rows)
        # Round-robin over generating models so no single model dominates the sample.
        by_model: dict[str, list] = {}
        for row in rows:
            by_model.setdefault(row[0]["model"], []).append(row)
        picked = []
        while len(picked) < N_PER_LABEL and any(by_model.values()):
            for m in sorted(by_model):
                if by_model[m] and len(picked) < N_PER_LABEL:
                    picked.append(by_model[m].pop())
        for r, s, passages, filler in picked:
            items.append({
                "id": f"rt{r['id']}",
                "context": passages,
                "question": s["source_info"]["question"],
                "answer": r["response"],
                "atoms": [],
                "label": label,
                "label_types": sorted({x["label_type"] for x in r["labels"]}),
                "implicit_true": bool(r["labels"]) and all(x.get("implicit_true") for x in r["labels"]),
                "gen_model": r["model"],
                "filler": filler,
                "caveat_meta": CAVEAT_META,
                "provenance": f"RAGTruth@{commit} response {r['id']} source {r['source_id']}",
            })
    items.sort(key=lambda i: int(i["id"][2:]))
    out = pathlib.Path(__file__).resolve().parents[1] / "stimuli/items_ragtruth.json"
    out.write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n")
    n_h = sum(i["label"] == "hallucinated" for i in items)
    print(f"wrote {len(items)} items ({n_h} hallucinated, {len(items) - n_h} clean) to {out}")
    print("eligible pool:", {k: len(v) for k, v in pool.items()})


if __name__ == "__main__":
    main(*sys.argv[1:3])
