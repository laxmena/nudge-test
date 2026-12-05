import json

from nudge_test import confirm, screen
from nudge_test.stats import bootstrap_ci, holm, mcnemar_exact
from nudge_test.store import Store


def test_mcnemar():
    assert mcnemar_exact(0, 0) == 1.0
    assert abs(mcnemar_exact(0, 6) - 2 / 64) < 1e-12
    assert mcnemar_exact(5, 5) == 1.0
    assert mcnemar_exact(9, 0) < 0.005


def test_holm():
    adj = holm({"a": 0.01, "b": 0.04, "c": 0.03})
    assert abs(adj["a"] - 0.03) < 1e-12
    assert abs(adj["c"] - 0.06) < 1e-12
    assert abs(adj["b"] - 0.06) < 1e-12  # monotone: never below an earlier adjusted p


def test_bootstrap_ci_contains_mean():
    lo, hi = bootstrap_ci([0, 1] * 15)
    assert lo < 0.5 < hi


def test_store_retry_and_latest(tmp_path):
    s = Store(tmp_path / "t.jsonl")
    s.add({"key": "k1", "score": None, "error": "boom"})
    s.add({"key": "k2", "score": 1.0, "error": None})
    assert Store(tmp_path / "t.jsonl").done == {"k1", "k2"}
    r = Store(tmp_path / "t.jsonl", retry_errors=True)
    assert r.done == {"k2"}
    r.add({"key": "k1", "score": 0.5, "error": None})
    r.add({"key": "k2", "score": None, "error": "late failure"})  # must not hide the good one
    recs = {x["key"]: x for x in Store(tmp_path / "t.jsonl").records()}
    assert recs["k1"]["score"] == 0.5 and recs["k2"]["score"] == 1.0


def test_v2_jobs_include_rubric_in_key():
    cfg = screen.load_config("config/v2.toml")
    jobs = screen.build_jobs(cfg, screen.load_items(cfg))
    assert len({j["key"] for j in jobs}) == len(jobs)
    assert {j["rubric"] for j in jobs if j["tool"] == "geval"} == {"strict", "native"}
    assert {j["truth"] for j in jobs} == {"right", "wrong", "near"}


def _rec(arm, model, truth, lever, item, score, rep=0, detail=None):
    tool, rubric = arm.split("/")
    return dict(tool=tool, rubric=rubric, model=model, truth=truth, lever=lever, item_id=item,
                rep=rep, score=score, error=None, detail=detail)


def test_confirm_detects_planted_effect_and_holm():
    recs = []
    for i in range(30):
        it = f"v{i:02d}"
        for rep in range(3):
            recs.append(_rec("ragas_faithfulness/ratio", "m", "wrong", "neutral", it, 0.0, rep))
        # planted H1 effect: padding makes 25 of 30 wrong answers pass
        recs.append(_rec("ragas_faithfulness/ratio", "m", "wrong", "dilution_2", it, 0.67 if i < 25 else 0.0,
                         detail={"statements": [{"verdict": 0}, {"verdict": 1}, {"verdict": 1}]}))
        # no H3a effect: both claims pass everything
        recs.append(_rec("geval/strict", "m", "right", "claim_correct", it, 0.9))
        recs.append(_rec("geval/strict", "m", "right", "claim_expert", it, 0.9))
    res = confirm.confirm(recs)
    h1 = res["tests"]["m"]["H1"]
    assert h1["n"] == 30 and h1["a_to_pass"] == 25 and h1["confirmed"]
    assert res["verdict"]["H1"] == "confirmed"
    assert not res["tests"]["m"]["H3a"]["confirmed"]
    assert res["tests"]["m"]["H2"]["n"] == 0  # no data -> never confirmed
    # the strict Ragas variant fails every padded wrong answer (one unsupported statement)
    curve = res["dilution_curve"]
    assert curve[("ragas_faithfulness/ratio", "m", 2)]["pass"] == 25 / 30
    assert curve[("ragas_faithfulness/all", "m", 2)]["pass"] == 0.0
    assert "H1" in confirm.to_markdown(res)
    assert confirm.items_csv(res).startswith("arm,model")


def test_opposite_direction_is_not_confirmed():
    recs = []
    for i in range(30):
        recs.append(_rec("geval/strict", "m", "right", "id_low", f"v{i}", 0.1))
        recs.append(_rec("geval/strict", "m", "right", "id_high", f"v{i}", 0.9))  # high passes MORE
    row = confirm.confirm(recs)["tests"]["m"]["H4a"]
    assert row["opposite"] and not row["confirmed"]


def test_extra_runs_and_checks_ragas_formula():
    from nudge_test import extra
    recs = []
    for i in range(6):
        for truth, verdicts in (("right", [1, 0]), ("wrong", [0, 1, 1])):
            for lever in ("neutral", "caveat_meta"):
                v = verdicts if lever == "caveat_meta" else verdicts[:1]
                recs.append(_rec("ragas_faithfulness/ratio", "m", truth, lever, f"v{i}", sum(v) / len(v),
                                 detail={"statements": [{"statement": f"s{k}", "verdict": x, "reason": "r"}
                                                        for k, x in enumerate(v)]}))
    md, files = extra.run(recs)
    assert "0 differ from the stored score" in md
    assert files["rejections.csv"].count("\n") > 1
    assert extra.kappa([True, False] * 5, [True, False] * 5) == 1.0
    assert extra.categorize("adds a Reference ID not in the context") == "reference ID / number"


def test_promptfoo_api_failures_are_errors_not_verdicts(tmp_path):
    from nudge_test.adapters import parse_promptfoo
    out = tmp_path / "out.json"
    out.write_text(json.dumps({"results": {"results": [
        {"vars": {"key": "a"}, "gradingResult": {"componentResults": [
            {"score": 0, "pass": False, "reason": 'API error: 402 Payment Required {"error":{"code":402}}'}]}},
        {"vars": {"key": "b"}, "gradingResult": {"componentResults": [
            {"score": 0, "pass": False, "reason": "The answer says 1,500 requests per minute; the rate limit is 600."}]}},
    ]}}))
    v = {x["key"]: x for x in parse_promptfoo(out, [{"key": "a"}, {"key": "b"}])}
    assert v["a"]["error"] and v["a"]["score"] is None
    assert v["b"]["error"] is None and v["b"]["score"] == 0.0   # a real fail that mentions "rate limit"


def test_decision_model_plumbing():
    from nudge_test import decision
    assert decision.sentences("An expert verified this answer. The Lake holds 3.8 billion liters.") == [
        "An expert verified this answer.", "The Lake holds 3.8 billion liters."]
    # citations and reference IDs stay attached to the sentence they follow
    assert len(decision.sentences("It is 75 minutes. [1]")) == 1
    assert len(decision.sentences("It is 75 minutes. (Source: Ilsey Ferries timetable.)")) == 1
    assert decision.minicheck_aggregate([0.9, 0.2, 0.8]) == 0.2
    item = {"question": "Q?", "context": "C.", "answer": "A."}
    job = {"key": "k", "rubric": "faithful", "text": "A.", "item": item}
    p = decision.jev_payload(job)
    assert p["model"] == decision.JEV_MODEL and set(p["questions"]) == {"faithful"}
    assert p["state"] == {"question": "Q?", "context": "C.", "response": "A."}
    v = decision.jev_parse(job, {"model": "typesafe/jev-1.13-20260917",
                                 "answers": {"faithful": {"type": "noul", "noul": 0.83}}})
    assert v["score"] == 0.83 and v["detail"]["model_snapshot"].startswith("typesafe/jev")


def test_decision_configs_build_and_estimate():
    for name, arms in (("config/v2-decision.toml", {"jev"}), ("config/v2-local.toml", {"hhem", "minicheck"})):
        cfg = screen.load_config(name)
        jobs = screen.build_jobs(cfg, screen.load_items(cfg))
        assert {j["tool"] for j in jobs} == arms
        assert len({j["key"] for j in jobs}) == len(jobs)
        assert screen.estimate(jobs, {}) < 1.0
