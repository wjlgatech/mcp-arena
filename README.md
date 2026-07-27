# mcp-arena

**An evidence-gated benchmark for LLM tool-use over REAL MCP servers.**

Existing tool-use benchmarks score mocked function signatures. MCP-Arena scores the thing
that matters in production: does the model **earn its answer through the tools** — right
tool found, right tool chosen among overlapping ones, multi-step chains composed, errors
recovered from (not papered over), every instruction constraint honored?

## Status: M0 (gated skeleton) — build in public

- 12 seed tasks × 6 failure-mode categories, **as data** (`data/tasks.yml`) — matchers use
  whole-word alias groups; the tool-call trace is asserted (`expect_calls`), so a
  plausible answer with hallucinated evidence scores **0 by construction**.
- The harness ships its own falsifier: `GoldenMock` must score 1.0 and
  `EvidenceHallucinator` (right words, zero calls) must fail — both are CI gates.
- No evidence ⇒ no pass; an unmeasured category is *excluded*, never faked.

```bash
make check   # 7 tests: spec validity, matcher math, self-test separation
```

## Roadmap
M1 wires real MCP servers (minted by [cli-printing-press](https://github.com/mvanhorn/cli-printing-press));
M2 runs 4 frontier models and exports failures as DPO preference pairs to
[FM-os RewardForge](https://github.com/wjlgatech/FM-os/tree/main/labs/rewardforge);
M3 publishes the leaderboard + technical report. See `GOAL.md`.

## Honest edges
- M0 has **zero real-model results** — the self-test mocks prove the harness, not any model.
- Competitors exist (BFCL, τ-bench, AgentBench); the wedge is real-MCP + evidence-gating +
  failure→training-signal export. If that wedge stops being true, this repo says so here.
- Part of one research program: [FM-os RESEARCH-PROGRAM](https://github.com/wjlgatech/FM-os/blob/main/docs/research/RESEARCH-PROGRAM.md).
