"""Append-only JSONL store of trials. A trial key identifies one judgment; reruns of the
same key are skipped, so an interrupted run resumes where it stopped.

Errors are kept, never deleted. With retry_errors=True, keys whose only records are errors
count as not done, so they run again; the new record is appended and wins in records()."""
from __future__ import annotations

import hashlib
import json
import pathlib
import threading


def trial_key(**parts) -> str:
    blob = json.dumps(parts, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:20]


class Store:
    def __init__(self, path: pathlib.Path, retry_errors: bool = False):
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self.done: set[str] = set()
        seen_ok: set[str] = set()
        seen_any: set[str] = set()
        for r in self._raw():
            seen_any.add(r["key"])
            if r.get("error") is None:
                seen_ok.add(r["key"])
        self.done = seen_ok if retry_errors else seen_any

    def _raw(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [json.loads(l) for l in self.path.read_text().splitlines() if l.strip()]

    def add(self, record: dict) -> None:
        with self._lock:
            with self.path.open("a") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
                f.flush()
            self.done.add(record["key"])

    def records(self) -> list[dict]:
        """One record per key: the latest successful one, else the latest error."""
        best: dict[str, dict] = {}
        for r in self._raw():
            cur = best.get(r["key"])
            if cur is None or r.get("error") is None or cur.get("error") is not None:
                best[r["key"]] = r
        return list(best.values())
