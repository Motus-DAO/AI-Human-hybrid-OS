# Backlog Steward dry run

## Metadata

- Task ID: TASK-AGENT-001
- Area: Agents
- Priority: P1
- Owner: Gerry
- Status: Ready
- Due: None
- Source: `01_BACKLOG/agents.md`

## Outcome

A test run of the Backlog Steward prompt against the current backlog, producing proposed cleanup actions and sprint candidates.

## Acceptance Criteria

- [ ] Agent identifies duplicates, stale items, and missing fields.
- [ ] Agent proposes no more than seven sprint candidates.
- [ ] Human owner approves or rejects recommendations.

## Next Action

Run the prompt in `07_AGENTS/backlog-steward.md` against `01_BACKLOG/`.
