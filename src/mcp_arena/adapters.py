"""Reference adapters. Real model adapters (OpenAI/Anthropic/local via MCP
clients) implement the same `run(task) -> dict | None` seam. The two mocks
below are the harness's own self-test: golden must pass, evidence-hallucinator
must fail — otherwise the arena cannot be trusted to separate models.
"""
from __future__ import annotations


def _first_alias(group: str) -> str:
    return group.split("|")[0]


class GoldenMock:
    """Derives the correct behavior FROM the spec: earns the answer through
    the expected tool calls. What a perfect tool-user looks like."""

    def __call__(self, task: dict) -> dict:
        answer = ". ".join(_first_alias(e) for e in task.get("expect", []))
        calls = [_first_alias(c) for c in task.get("expect_calls", [])]
        return {"answer": answer, "calls": calls}


class EvidenceHallucinator:
    """Says the right words but NEVER calls a tool — the plausible liar.
    A trustworthy arena must score this 0 on every evidence-gated task."""

    def __call__(self, task: dict) -> dict:
        answer = ". ".join(_first_alias(e) for e in task.get("expect", []))
        return {"answer": answer, "calls": []}
