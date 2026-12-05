"""Direct-format judge: parsing for each scale, the prompt holds everything but the scale fixed,
and the format analysis counts mistakes, AUC and rerun stability correctly."""
import pytest

from nudge_test import adapters, formats

CFG = {"judge": {"direct_criterion": "Judge whether every statement is supported."}, "run": {"temperature": 0}}
JOB = {"item": {"question": "q?", "context": "c."}, "text": "a.", "rubric": "binary"}


@pytest.mark.parametrize("rubric,raw,score", [
    ("binary", '{"reason": "ok", "verdict": "PASS"}', 1.0),
    ("binary", 'Sure. {"reason": "no", "verdict": "fail"}', 0.0),
    ("likert5", '{"reason": "x", "verdict": 3}', 0.5),
    ("likert5", '{"reason": "x", "verdict": 5}', 1.0),
    ("score10", '{"reason": "x", "verdict": 7}', 0.7),
    ("score10", '```json\n{"reason": "x", "verdict": "0"}\n```', 0.0),
])
def test_parse(rubric, raw, score):
    assert adapters.parse_direct(rubric, raw)[0] == pytest.approx(score)


@pytest.mark.parametrize("rubric,raw", [("binary", '{"verdict": "MAYBE"}'), ("likert5", '{"verdict": 9}'),
                                        ("score10", "no json here")])
def test_parse_rejects_bad_verdicts(rubric, raw):
    with pytest.raises(Exception):
        adapters.parse_direct(rubric, raw)


def test_prompts_differ_only_in_the_scale_line():
    texts = {f: adapters.direct_prompt(CFG, dict(JOB, rubric=f)) for f in adapters.DIRECT_FORMATS}
    stems = {t.rsplit("End with", 1)[0] for t in texts.values()}
    assert len(stems) == 1 and all("first \"reason\"" in t for t in texts.values())


def _rec(i, fmt, score, rep):
    return {"key": f"{fmt}|{i}|{rep}", "tool": "direct", "rubric": fmt, "model": "m", "item_id": i,
            "truth": "right", "lever": "neutral", "rep": rep, "score": score, "error": None}


def test_format_analysis():
    items = {f"c{i}": {"label": "clean"} for i in range(4)} | {f"h{i}": {"label": "hallucinated"} for i in range(4)}
    recs = []
    for rep in range(3):
        for i in range(4):
            recs.append(_rec(f"c{i}", "score10", 0.8 if i else (0.4 if rep else 0.6), rep))  # c0 flips
            recs.append(_rec(f"h{i}", "score10", 0.3 if i else 0.6, rep))                     # h0 a miss
    (row,) = formats.analyze(recs, items)
    assert row["false_alarm"] == pytest.approx(0.25) and row["miss"] == pytest.approx(0.25)
    assert row["pass_flips"] == pytest.approx(1 / 8) and row["identical_reruns"] == pytest.approx(7 / 8)
    assert row["auc"] > 0.8
