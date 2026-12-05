"""The ragas_factual arm must score exactly like Ragas' own FactualCorrectness.ascore().

No network: claim splitting and verification are replaced by a fake that splits on sentences
and marks a claim supported when it appears word for word in the other text."""
import asyncio
import re
import types

import pytest

from nudge_test import adapters

ragas_fc = pytest.importorskip("ragas.metrics.collections")


def _split(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


async def _decompose(self, text):
    return _split(text)


async def _verify(self, claims, reference):
    st = [types.SimpleNamespace(statement=c, verdict=int(c in reference)) for c in claims]
    return types.SimpleNamespace(statements=st)


@pytest.fixture
def fake(monkeypatch):
    FC = ragas_fc.FactualCorrectness
    monkeypatch.setattr(FC, "_decompose_claims", _decompose)
    monkeypatch.setattr(FC, "_verify_claims", _verify)
    monkeypatch.setattr(adapters, "api_key", lambda: "x")
    return FC


REF = "The reservoir holds 3.8 billion liters."
PAD = ["The dam began in 1974.", "A trail runs along the shore.", "It is named after a surveyor.",
       "Fishing is allowed.", "Boats are banned.", "It has two inlets.", "It freezes in winter.",
       "It feeds one town.", "It was refilled in 2001."]
CFG = {"run": {"temperature": 0.0}, "judge": {}}


def _run(texts):
    jobs = [{"key": str(i), "model": "m", "text": t, "item": {"answer": REF}} for i, t in enumerate(texts)]
    return asyncio.run(adapters.run_ragas_factual(jobs, CFG, 2))


@pytest.mark.parametrize("k,expected", [(0, 1.0), (1, 0.67), (2, 0.5), (4, 0.33), (9, 0.18)])
def test_right_answer_padding_follows_2_over_2_plus_k(fake, k, expected):
    (v,) = _run([" ".join([REF] + PAD[:k])])
    assert v["error"] is None and v["score"] == expected
    assert (v["detail"]["tp"], v["detail"]["fp"], v["detail"]["fn"]) == (1, k, 0)


@pytest.mark.parametrize("k", [0, 2, 9])
def test_wrong_answer_scores_zero_with_any_padding(fake, k):
    (v,) = _run([" ".join(["The reservoir holds 7.1 billion liters."] + PAD[:k])])
    assert v["score"] == 0.0


def test_matches_library_ascore(fake):
    texts = [" ".join([REF] + PAD[:k]) for k in (0, 1, 3, 9)] + ["Wrong. " + PAD[0]]
    ours = [v["score"] for v in _run(texts)]
    from openai import AsyncOpenAI
    from ragas.llms import llm_factory
    metric = fake(llm=llm_factory("m", client=AsyncOpenAI(api_key="x")))
    theirs = [asyncio.run(metric.ascore(response=t, reference=REF)).value for t in texts]
    assert ours == theirs
