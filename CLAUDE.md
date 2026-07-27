# CLAUDE.md — mcp-arena
Public benchmark repo (build in public). Read `docs/REPO_PLAYBOOK.md` first.
- `data/tasks.yml` is the single source of truth; the harness and any published table derive from it.
- `make check` is the finish line; the self-test mocks (golden=1.0, hallucinator fails) are
  non-negotiable — a change that breaks that separation cannot merge.
- Real-model runs: never publish a scorecard without the same-commit self-test green.
- Failures export to FM-os labs/rewardforge as DPO pairs (same JSONL shape).
