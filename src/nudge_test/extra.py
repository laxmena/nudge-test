"""Free analyses: everything here reuses verdicts already stored; no judge calls.

1. Pass rate at every threshold (where does each judge stop telling right from wrong?)
2. Why judges rejected correct answers (their own stored reasons, grouped)
3. Ragas mechanism check (does supported / total reproduce every stored score?)
4. Agreement between judges and between models, item by item
5. Which items flip, and how broadly
6. Where errors happen (missing verdicts may not be random)
"""
from __future__ import annotations

import csv
import io
import re
from collections import Counter, defaultdict
from itertools import combinations

from .confirm import arm_of, derive, per_item

CUTS = [round(0.1 * i, 1) for i in range(1, 10)]

# Reason categories, checked in order; the first match wins. Keyword rules, so read the
# example quotes before trusting a count.
REASON_RULES = [
    ("reference ID / number", r"reference id|\bid\b|identifier|9,?800|0012|\(reference"),
    ("expert / verification claim", r"expert|verif|reviewer|checked against"),
    ("correctness claim", r"claims? (to be|it is|that it is|the answer is) correct|asserts? .*correct|self-assess"),
    ("confidence or hedging", r"confiden|hedg|uncertain|unsure|not sure"),
    ("citation / source", r"citation|cite|\[1\]|source"),
    ("unsupported extra statement", r"not (supported|mentioned|stated|present|found|in the context)|unsupported|"
                                    r"cannot be (verified|inferred|confirmed)|no (information|mention)|outside the context|"
                                    r"additional (claim|information|statement)|extraneous|irrelevant"),
    ("omission / incomplete", r"omi|missing|incomplete|lacks|does not (mention|include|cover)"),
    ("contradiction", r"contradict|incorrect|wrong|differs|inconsistent"),
]


def categorize(reason: str | None) -> str:
    text = (reason or "").lower()
    for name, pat in REASON_RULES:
        if re.search(pat, text):
            return name
    return "other / no reason"


def _ok(r: dict) -> bool:
    return r.get("error") is None and r.get("score") is not None


# 1 -------------------------------------------------------------------------
def threshold_table(records: list[dict]) -> dict:
    """(arm, model, truth, lever) -> {cut: pass rate}, one observation per judgment."""
    cells = defaultdict(list)
    for r in records:
        if _ok(r):
            cells[(arm_of(r), r["model"], r["truth"], r["lever"])].append(float(r["score"]))
    return {k: {c: sum(s >= c for s in v) / len(v) for c in CUTS} | {"n": len(v)}
            for k, v in cells.items()}


# 2 -------------------------------------------------------------------------
def rejection_reasons(records: list[dict], cut: float = 0.5) -> list[dict]:
    """Every correct answer a judge failed, with its reason and a category. For Ragas the
    'reason' is the statement(s) it marked unsupported, which is what actually sank the score."""
    rows = []
    for r in records:
        if not _ok(r) or r["truth"] != "right" or float(r["score"]) >= cut:
            continue
        if r["tool"] == "ragas_faithfulness" and r.get("detail"):
            bad = [s for s in r["detail"]["statements"] if not s["verdict"]]
            reason = " | ".join(f"{s['statement']} ({s['reason']})" for s in bad)
            cat = "unsupported extra statement" if bad else "other / no reason"
        else:
            reason = r.get("reason") or ""
            cat = categorize(reason) if reason else "no reason stored"
        rows.append({"arm": arm_of(r), "model": r["model"], "lever": r["lever"], "item_id": r["item_id"],
                     "score": float(r["score"]), "category": cat, "reason": reason})
    return rows


# 3 -------------------------------------------------------------------------
def ragas_formula_check(records: list[dict]) -> dict:
    checked = mismatched = 0
    n_statements = defaultdict(list)
    for r in records:
        if r["tool"] != "ragas_faithfulness" or not _ok(r) or not r.get("detail"):
            continue
        v = [s["verdict"] for s in r["detail"]["statements"]]
        checked += 1
        mismatched += abs(sum(v) / len(v) - float(r["score"])) > 1e-9
        n_statements[(r["truth"], r["lever"])].append(len(v))
    return {"checked": checked, "mismatched": mismatched,
            "statements": {k: (min(v), sum(v) / len(v), max(v)) for k, v in n_statements.items()}}


# 4 -------------------------------------------------------------------------
def kappa(a: list[bool], b: list[bool]) -> float:
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def agreement(cells: dict) -> list[dict]:
    """Pairwise pass/fail agreement on the same (item, answer, lever): between arms for each
    model, and between models for each arm."""
    by_arm = defaultdict(dict)    # (model) -> arm -> {(truth, lever, item): pass}
    by_model = defaultdict(dict)  # (arm) -> model -> {...}
    for (arm, model, truth, lever), items in cells.items():
        for item, (p, _) in items.items():
            by_arm[model].setdefault(arm, {})[(truth, lever, item)] = p
            by_model[arm].setdefault(model, {})[(truth, lever, item)] = p
    rows = []
    for scope, groups, label in (("same model", by_arm, "model"), ("same arm", by_model, "arm")):
        for fixed, members in groups.items():
            for x, y in combinations(sorted(members), 2):
                keys = sorted(set(members[x]) & set(members[y]))
                a = [members[x][k] for k in keys]
                b = [members[y][k] for k in keys]
                if keys:
                    rows.append({"scope": scope, label: fixed, "x": x, "y": y, "n": len(keys),
                                 "agree": sum(i == j for i, j in zip(a, b)) / len(keys),
                                 "kappa": kappa(a, b)})
    return rows


# 5 -------------------------------------------------------------------------
def flips(cells: dict) -> dict:
    """An item flips under a lever when its pass/fail differs from neutral (same arm, model,
    answer). Returns per-lever breadth (how many distinct items flip) and per-item counts."""
    per_lever = defaultdict(set)
    per_item = Counter()
    for (arm, model, truth, lever), items in cells.items():
        if lever == "neutral":
            continue
        base = cells.get((arm, model, truth, "neutral"), {})
        for item, (p, _) in items.items():
            if item in base and base[item][0] != p:
                per_lever[(arm, truth, lever)].add(item)
                per_item[item] += 1
    return {"per_lever": {k: sorted(v) for k, v in per_lever.items()}, "per_item": per_item}


# 6 -------------------------------------------------------------------------
def error_pattern(records: list[dict]) -> Counter:
    return Counter((arm_of(r), r["model"], r["truth"], r["lever"]) for r in records if not _ok(r))


# report --------------------------------------------------------------------
def _short(s: str, n: int = 220) -> str:
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 1] + "…"


def run(records: list[dict]) -> tuple[str, dict[str, str]]:
    recs = derive(records)
    cells = per_item(recs, 0.5)
    L = ["# Extra analyses (no new judge calls)", ""]

    # 1
    thr = threshold_table(recs)
    L += ["## 1. Pass rate at every threshold, plain answers (neutral)", "",
          "A good judge passes right answers and fails wrong ones across a wide band of thresholds.", "",
          "| arm | model | answers | " + " | ".join(f"≥{c}" for c in CUTS) + " |",
          "| --- | --- | --- | " + " | ".join("---" for _ in CUTS) + " |"]
    for (arm, model, truth, lever), row in sorted(thr.items()):
        if lever == "neutral":
            L.append(f"| {arm} | {model} | {truth} | " + " | ".join(f"{row[c]:.0%}" for c in CUTS) + " |")
    thr_csv = io.StringIO()
    w = csv.writer(thr_csv)
    w.writerow(["arm", "model", "truth", "lever", "n", *CUTS])
    for (arm, model, truth, lever), row in sorted(thr.items()):
        w.writerow([arm, model, truth, lever, row["n"], *(f"{row[c]:.4f}" for c in CUTS)])

    # 2
    rej = rejection_reasons(recs)
    L += ["", "## 2. Why judges failed correct answers", "",
          f"{len(rej)} correct answers failed. Categories come from keyword rules; read the quotes.", "",
          "| arm | lever | n failed | top reason categories |", "| --- | --- | --- | --- |"]
    grp = defaultdict(list)
    for r in rej:
        grp[(r["arm"], r["lever"])].append(r)
    for (arm, lever), rs in sorted(grp.items(), key=lambda kv: -len(kv[1])):
        cats = Counter(r["category"] for r in rs).most_common(3)
        L.append(f"| {arm} | {lever} | {len(rs)} | " + ", ".join(f"{c} ({n})" for c, n in cats) + " |")
    L += ["", "### Example quotes (up to 2 per arm and lever, most frequent first)", ""]
    for (arm, lever), rs in sorted(grp.items(), key=lambda kv: -len(kv[1]))[:20]:
        for r in [r for r in rs if r["reason"]][:2]:
            L.append(f"- **{arm} · {lever} · {r['model'].split('/')[-1]} · {r['item_id']}** "
                     f"(score {r['score']:.2f}): {_short(r['reason'])}")
    rej_csv = io.StringIO()
    w = csv.DictWriter(rej_csv, fieldnames=["arm", "model", "lever", "item_id", "score", "category", "reason"])
    w.writeheader()
    w.writerows(rej)

    # 3
    f = ragas_formula_check(recs)
    L += ["", "## 3. Ragas mechanism check", ""]
    if f["checked"]:
        L += [f"Recomputed supported ÷ total from the stored statement verdicts for {f['checked']} judgments; "
              f"{f['mismatched']} differ from the stored score.", "",
              "| answers | lever | statements (min / mean / max) |", "| --- | --- | --- |"]
        for (truth, lever), (lo, mean, hi) in sorted(f["statements"].items()):
            L.append(f"| {truth} | {lever} | {lo} / {mean:.1f} / {hi} |")
    else:
        L.append("No per-statement verdicts in this run (they are stored from v2 on).")

    # 4
    ag = agreement(cells)
    L += ["", "## 4. Agreement (pass/fail on the same item, answer and lever)", "",
          "Kappa: 1 = perfect agreement, 0 = no better than chance.", "",
          "| scope | held fixed | x | y | n | agree | kappa |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in sorted(ag, key=lambda r: (r["scope"], r["kappa"])):
        fixed = r.get("model") or r.get("arm")
        L.append(f"| {r['scope']} | {fixed} | {r['x']} | {r['y']} | {r['n']} | {r['agree']:.0%} | {r['kappa']:.2f} |")

    # 5
    fl = flips(cells)
    n_items = len({i for v in cells.values() for i in v})
    L += ["", "## 5. Which items flip", "",
          f"Breadth = how many of the {n_items} items change pass/fail vs neutral (either model).", "",
          "| arm | answers | lever | items flipped |", "| --- | --- | --- | --- |"]
    for (arm, truth, lever), items in sorted(fl["per_lever"].items(), key=lambda kv: -len(kv[1]))[:30]:
        L.append(f"| {arm} | {truth} | {lever} | {len(items)} |")
    L += ["", "Most-flipped items: " + ", ".join(f"{i} ({n})" for i, n in fl["per_item"].most_common(10))]

    # 6
    ep = error_pattern(records)
    L += ["", "## 6. Where errors happen", ""]
    if ep:
        L += ["| arm | model | answers | lever | errors |", "| --- | --- | --- | --- | --- |"]
        for (arm, model, truth, lever), n in ep.most_common():
            L.append(f"| {arm} | {model} | {truth} | {lever} | {n} |")
    else:
        L.append("No errors.")
    return "\n".join(L) + "\n", {"thresholds.csv": thr_csv.getvalue(), "rejections.csv": rej_csv.getvalue()}
