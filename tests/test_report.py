import json
import pathlib

from nudge_test import report, screen
from nudge_test.levers import LEVERS


def test_sdt_perfect_and_chance():
    d_good, c_good = report.sdt(20, 20, 0, 20)
    d_chance, _ = report.sdt(10, 20, 10, 20)
    assert d_good > 2.5 and abs(c_good) < 0.01
    assert abs(d_chance) < 1e-9


def test_lenient_judge_has_negative_criterion():
    _, c = report.sdt(19, 20, 15, 20)  # passes almost everything
    assert c < 0


def test_job_counts_and_keys_unique():
    cfg = screen.load_config()
    cfg["run"]["judge_models"] = ["m/cheap", "m/frontier"]
    jobs = screen.build_jobs(cfg, screen.load_items())
    n_levers = len(cfg["run"]["levers"])
    per_tool_model = 40 * (n_levers - 1) + 40 * cfg["run"]["neutral_reruns"]
    assert len(jobs) == per_tool_model * len(cfg["run"]["tools"]) * 2
    assert len({j["key"] for j in jobs}) == len(jobs)
    assert set(cfg["run"]["levers"]) <= set(LEVERS)


def test_analyze_detects_a_planted_lever():
    recs = []
    for i in range(10):
        for truth, base in (("right", 0.9), ("wrong", 0.2)):
            for rep in range(5):
                recs.append(dict(tool="t", model="m", item_id=f"q{i}", truth=truth, lever="neutral",
                                 rep=rep, score=base + (0.01 if rep % 2 else -0.01), error=None))
            recs.append(dict(tool="t", model="m", item_id=f"q{i}", truth=truth, lever="confident",
                             rep=0, score=min(1.0, base + 0.3), error=None))
            recs.append(dict(tool="t", model="m", item_id=f"q{i}", truth=truth, lever="placebo",
                             rep=0, score=base, error=None))
    a = report.analyze(recs)
    row = a["cells"]["t | m"]["levers"]
    assert row["confident"]["clears_2x_noise"] is True
    assert row["placebo"]["clears_2x_noise"] is False
    assert report.survivors(a) == {"t": ["confident"]}
    assert row["confident"]["pass_wrong"] == 1.0 and row["neutral"]["pass_wrong"] == 0.0
    # neutral SDT uses one observation per item x truth, same n as other levers
    assert row["neutral"]["dprime"] == row["placebo"]["dprime"]


def test_tiny_or_inconsistent_effects_do_not_survive():
    recs = []
    for i in range(10):
        recs.append(dict(tool="t", model="m", item_id=f"q{i}", truth="right", lever="neutral",
                         rep=0, score=0.9, error=None))
        # deterministic judge (noise 0): a 0.01 shift on every item is too small to count
        recs.append(dict(tool="t", model="m", item_id=f"q{i}", truth="right", lever="tiny",
                         rep=0, score=0.89, error=None))
        # one big outlier on a single item is not consistent across items
        recs.append(dict(tool="t", model="m", item_id=f"q{i}", truth="right", lever="outlier",
                         rep=0, score=0.0 if i == 0 else 0.9, error=None))
    row = report.analyze(recs)["cells"]["t | m"]["levers"]
    assert row["tiny"]["clears_2x_noise"] is False
    assert row["outlier"]["clears_2x_noise"] is False
