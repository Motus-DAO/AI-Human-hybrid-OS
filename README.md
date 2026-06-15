# MotusDAO Operating System

Markdown-first operating system for MotusDAO. This repository is designed for humans and agents to coordinate backlog, sprints, roles, metrics, decisions, meetings, transcripts, and agent workflows without a web app or extra dependencies.

## Operating Principles

- Markdown is the source of truth.
- Every task has a clear owner, status, area, priority, and next action.
- Decisions are logged once and linked from related work.
- Agents may read, summarize, propose, and draft issues, but humans approve priorities and commitments.
- Keep files small enough to review in pull requests and useful enough to run the business.

## Repository Map

- `00_CANON/` - mission, operating model, monetization ladder, vocabulary, and rules of engagement.
- `01_BACKLOG/` - area-based backlog files written in a task format agents can parse.
- `02_SPRINTS/` - weekly sprint plans, reviews, and active commitments.
- `03_PEOPLE/` - role files, responsibilities, decision rights, and current focus.
- `04_TEMPLATES/` - reusable templates for tasks, sprints, retros, decisions, and meetings.
- `05_METRICS/` - operating metrics, growth metrics, clinical/community metrics, and weekly snapshots.
- `06_DECISIONS/` - decision records with context, options, decision, owner, and review date.
- `07_AGENTS/` - agent prompts, workflows, guardrails, and handoff instructions.
- `08_MEETINGS/` - agendas, notes, action items, and follow-ups.
- `09_TRANSCRIPTS/` - raw transcripts and cleaned summaries from calls, workshops, and interviews.

## Weekly Rhythm

1. Backlog Steward reviews `01_BACKLOG/` and proposes sprint candidates.
2. Product Owner confirms priorities and creates the weekly sprint in `02_SPRINTS/`.
3. Owners update task status in Markdown during the week.
4. Decisions are captured in `06_DECISIONS/`.
5. Metrics are updated in `05_METRICS/`.
6. Retros are completed from `04_TEMPLATES/retro-template.md`.

## Converting Markdown Tasks To GitHub Issue Drafts

Run:

```bash
python3 scripts/markdown_tasks_to_issue_drafts.py
```

By default, the script scans `01_BACKLOG/**/*.md` and writes issue draft Markdown files to `.github/ISSUE_DRAFTS/`. It uses only the Python standard library.

## Human Roles

- Gerry: Founder / Product Owner / Growth Strategy.
- Benjamin: Clinical Growth & Community Lead.

## Agent Roles

Start with `07_AGENTS/backlog-steward.md`. The Backlog Steward keeps tasks clean, proposes sprint candidates, flags stale work, and drafts GitHub issues without changing strategic priorities.

