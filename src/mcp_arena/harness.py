"""MCP-Arena scoring harness — spec-driven, evidence-gated, honest.

A model adapter is `run(task) -> {"answer": str, "calls": [str], ...} | None`
(None = could not measure — excluded, never faked). Scoring follows the FM-os
probe grammar: whole-word alias-group matchers over the answer, plus a
tool-call-trace check (`expect_calls`) so "right answer, hallucinated evidence"
cannot pass — the answer must be EARNED through the tools.
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

SPEC_PATH = Path(__file__).resolve().parents[2] / "data" / "tasks.yml"


def load_spec(path: Path = SPEC_PATH) -> dict:
    return yaml.safe_load(path.read_text())


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9 .]", " ", text.lower())


def _find(text: str, aliases: str) -> bool:
    t = _norm(text)
    return any(re.search(r"\b" + re.escape(_norm(a).strip()) + r"\b", t)
               for a in aliases.split("|"))


def score_answer(answer: str, task: dict) -> float:
    kind = task.get("match", "contains")
    expect = task.get("expect", [])
    if any(_find(answer, f) for f in task.get("forbid", [])):
        return 0.0
    if kind == "contains":
        return 1.0 if all(_find(answer, e) for e in expect) else 0.0
    if kind == "all_parts":
        return sum(1.0 for e in expect if _find(answer, e)) / max(len(expect), 1)
    raise ValueError(f"unknown matcher {kind}")


def score_calls(calls: list[str], task: dict) -> float:
    """Tool-call trace must contain the expected call groups IN ORDER."""
    if "expect_calls" not in task:
        return 1.0
    expected = task["expect_calls"]
    if not expected:  # honesty tasks: NO tool call is the correct behavior
        return 1.0 if not calls else 0.0
    pos = 0
    for group in expected:
        while pos < len(calls) and not _find(calls[pos], group):
            pos += 1
        if pos >= len(calls):
            return 0.0
        pos += 1
    return 1.0


def score_task(result: dict | None, task: dict) -> float | None:
    if result is None:
        return None  # not measured — excluded, never a fake zero or pass
    return score_answer(result.get("answer", ""), task) * score_calls(
        result.get("calls", []), task
    )


def run_suite(adapter, spec: dict) -> dict:
    per_cat: dict[str, list] = {c["id"]: [] for c in spec["categories"]}
    rows = []
    for task in spec["tasks"]:
        s = score_task(adapter(task), task)
        rows.append({"id": task["id"], "category": task["category"],
                     "score": s, "points": task["points"]})
        if s is not None:
            per_cat[task["category"]].append((s, task["points"]))
    categories = {}
    for cid, scored in per_cat.items():
        if not scored:
            categories[cid] = {"measured": False, "score": None}
        else:
            got = sum(s * p for s, p in scored)
            avail = sum(p for _, p in scored)
            categories[cid] = {"measured": True, "score": got / avail}
    measured = [c for c in categories.values() if c["measured"]]
    overall = (sum(c["score"] for c in measured) / len(measured)) if measured else None
    return {"tasks": rows, "categories": categories, "overall": overall,
            "unmeasured": [k for k, v in categories.items() if not v["measured"]]}
