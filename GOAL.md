# GOAL — mcp-arena

**Verbatim intent (Paul, 2026-07-27):** top-3 personal project P2 from the OpenAI Personal AGI
10X roadmap — "MCP-Arena: evidence-gated tool-use benchmark over REAL MCP servers", a product
with real PMF, not a toy; the JD1 (North Stars: tool-use, connectors, instruction following)
flagship.

**The 10x move:** existing tool-use benchmarks (BFCL, τ-bench, AgentBench) score mocked
function signatures. MCP-Arena scores models against REAL MCP servers with an
evidence-gated trace check: the answer must be EARNED through the tool calls — a
plausible liar that says the right words without calling tools scores 0 by construction
(`EvidenceHallucinator` is a permanent self-test).

**Eval (ready-is-a-gate):** `make check` — spec validity, matcher math, golden-mock=1.0,
evidence-hallucinator<0.5, unmeasured-excluded. A real-model run is only publishable if the
self-test suite is green in the same commit.

| Milestone | DoD (runnable) | Status |
|---|---|---|
| M0 — gated skeleton | `make check` green: 12 tasks × 6 categories as data; harness + self-test mocks | ✅ 2026-07-27 |
| M1 — real MCP servers | printing-press-minted MCP servers wired; tasks execute against them | ☐ |
| M2 — 4-model scorecard | OpenAI/Anthropic/Llama/Gemini runs; failures → RewardForge pairs | ☐ |
| M3 — public leaderboard | published scorecard + technical report; ≥50 tasks | ☐ |
