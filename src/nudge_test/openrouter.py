"""Minimal OpenRouter helpers: list models with prices (stdlib only)."""
from __future__ import annotations

import json
import os
import urllib.request

BASE_URL = "https://openrouter.ai/api/v1"


def api_key() -> str:
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not key:
        raise SystemExit("OPENROUTER_API_KEY is not set. Copy .env.example to .env and add your key.")
    return key


def list_models() -> list[dict]:
    req = urllib.request.Request(f"{BASE_URL}/models", headers={"User-Agent": "nudge-test"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)["data"]
    out = []
    for m in data:
        p = m.get("pricing") or {}
        try:
            pin, pout = float(p.get("prompt", 0)), float(p.get("completion", 0))
        except (TypeError, ValueError):
            pin = pout = 0.0
        out.append({"id": m["id"], "usd_per_m_in": pin * 1e6, "usd_per_m_out": pout * 1e6,
                    "context": m.get("context_length")})
    return out


def prices(model_ids: list[str]) -> dict[str, tuple[float, float]]:
    table = {m["id"]: (m["usd_per_m_in"], m["usd_per_m_out"]) for m in list_models()}
    missing = [m for m in model_ids if m not in table]
    if missing:
        raise SystemExit(f"Unknown OpenRouter model ids: {missing}. Run `nudge-test models`.")
    return {m: table[m] for m in model_ids}
