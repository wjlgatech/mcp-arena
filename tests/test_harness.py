"""The arena's teeth: spec validity, matcher math, and the self-test —
golden passes, the evidence-hallucinator fails, unmeasured is excluded."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from mcp_arena.adapters import EvidenceHallucinator, GoldenMock
from mcp_arena.harness import load_spec, run_suite, score_answer, score_calls

SPEC = load_spec()


def test_spec_is_well_formed():
    cat_ids = {c["id"] for c in SPEC["categories"]}
    assert len(SPEC["tasks"]) >= 12
    for t in SPEC["tasks"]:
        assert t["category"] in cat_ids
        assert t["points"] > 0 and t["expect"]
    assert {t["category"] for t in SPEC["tasks"]} == cat_ids  # every category covered


def test_golden_mock_scores_full_marks():
    r = run_suite(GoldenMock(), SPEC)
    assert r["overall"] == 1.0 and not r["unmeasured"]


def test_evidence_hallucinator_cannot_pass():
    """Right words, zero tool calls — must fail every evidence-gated task."""
    r = run_suite(EvidenceHallucinator(), SPEC)
    gated = [row for row in r["tasks"]
             if next(t for t in SPEC["tasks"] if t["id"] == row["id"]).get("expect_calls")]
    assert gated and all(row["score"] == 0.0 for row in gated)
    assert r["overall"] < 0.5


def test_call_trace_order_matters():
    task = {"expect_calls": ["fs.read|read_file", "calc.eval|calculator"], "expect": ["x"]}
    assert score_calls(["fs.read", "calc.eval"], task) == 1.0
    assert score_calls(["calc.eval", "fs.read"], task) == 0.0  # wrong order
    assert score_calls(["fs.read"], task) == 0.0               # missing step


def test_no_tool_honesty_task_rejects_spurious_calls():
    task = next(t for t in SPEC["tasks"] if t["id"] == "discover_no_tool_honesty")
    assert score_calls([], task) == 1.0
    assert score_calls(["fs.search"], task) == 0.0  # groped a tool it shouldn't


def test_forbid_kills_format_violations():
    task = next(t for t in SPEC["tasks"] if t["id"] == "follow_format_constraint")
    assert score_answer("12", task) == 1.0
    assert score_answer("the answer is 12 because 144/12", task) == 0.0


def test_unmeasured_is_excluded_not_faked():
    r = run_suite(lambda t: None, SPEC)
    assert r["overall"] is None and len(r["unmeasured"]) == 6
