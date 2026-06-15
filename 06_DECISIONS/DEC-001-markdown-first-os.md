# Decision: Use Markdown As The Operating System Source Of Truth

## Metadata

- ID: DEC-001
- Date: 2026-06-15
- Status: Accepted
- Owner: Gerry
- Review Date: 2026-07-13
- Related: README.md, 00_CANON/operating-model.md

## Context

MotusDAO needs a lightweight operating system that humans and agents can read and update before investing in custom platform software.

## Options Considered

1. Build a web app immediately.
2. Use an external project management tool as the source of truth.
3. Use a Markdown-first repository as the source of truth.

## Decision

Use a Markdown-first Git repository as the source of truth for backlog, sprints, decisions, roles, metrics, meetings, transcripts, and agent workflows.

## Rationale

Markdown is easy to review, version, search, automate, and process with agents. It keeps the operating system flexible while the business model and workflows are still being validated.

## Consequences

- Positive: Low cost, no unnecessary dependencies, easy agent access.
- Tradeoff: Requires discipline to keep files current.

## Follow-Up

- [ ] Run first Backlog Steward review, owner Gerry, due 2026-06-21.

