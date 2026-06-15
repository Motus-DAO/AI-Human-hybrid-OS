#!/usr/bin/env python3
"""Convert MotusDAO Markdown backlog tasks into GitHub issue draft files.

The parser expects tasks in this shape:

### TASK-ID: Title

- Area: Growth
- Status: Ready
- Priority: P1
- Owner: Name

#### Outcome
...

#### Acceptance Criteria
...

#### Next Action
...
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path


TASK_HEADER_RE = re.compile(r"^###\s+(?P<id>[A-Z]+-[A-Z]+-\d+):\s+(?P<title>.+?)\s*$")
SECTION_RE = re.compile(r"^####\s+(?P<name>.+?)\s*$")
META_RE = re.compile(r"^-\s+(?P<key>[A-Za-z ]+):\s*(?P<value>.*?)\s*$")


@dataclass
class Task:
    task_id: str
    title: str
    source: Path
    metadata: dict[str, str] = field(default_factory=dict)
    sections: dict[str, list[str]] = field(default_factory=dict)


def parse_tasks(path: Path) -> list[Task]:
    tasks: list[Task] = []
    current: Task | None = None
    current_section: str | None = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        header_match = TASK_HEADER_RE.match(raw_line)
        if header_match:
            current = Task(
                task_id=header_match.group("id"),
                title=header_match.group("title"),
                source=path,
            )
            tasks.append(current)
            current_section = None
            continue

        if current is None:
            continue

        section_match = SECTION_RE.match(raw_line)
        if section_match:
            current_section = section_match.group("name").strip()
            current.sections.setdefault(current_section, [])
            continue

        meta_match = META_RE.match(raw_line)
        if current_section is None and meta_match:
            key = meta_match.group("key").strip()
            current.metadata[key] = meta_match.group("value").strip()
            continue

        if current_section is not None:
            current.sections[current_section].append(raw_line)

    return tasks


def clean_section(lines: list[str]) -> str:
    text = "\n".join(lines).strip()
    return text if text else "_No details provided._"


def issue_body(task: Task, root: Path) -> str:
    relative_source = task.source.relative_to(root)
    area = task.metadata.get("Area", "Unspecified")
    priority = task.metadata.get("Priority", "Unspecified")
    owner = task.metadata.get("Owner", "Unassigned")
    status = task.metadata.get("Status", "Unspecified")
    due = task.metadata.get("Due", "None")
    outcome = clean_section(task.sections.get("Outcome", []))
    acceptance = clean_section(task.sections.get("Acceptance Criteria", []))
    next_action = clean_section(task.sections.get("Next Action", []))

    return f"""# {task.title}

## Metadata

- Task ID: {task.task_id}
- Area: {area}
- Priority: {priority}
- Owner: {owner}
- Status: {status}
- Due: {due}
- Source: `{relative_source}`

## Outcome

{outcome}

## Acceptance Criteria

{acceptance}

## Next Action

{next_action}
"""


def safe_filename(task: Task) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", task.title.lower()).strip("-")
    return f"{task.task_id.lower()}-{slug}.md"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create GitHub issue draft Markdown files from backlog tasks.")
    parser.add_argument("--root", default=".", help="Repository root. Defaults to current directory.")
    parser.add_argument("--input", default="01_BACKLOG", help="Input backlog directory.")
    parser.add_argument("--output", default=".github/ISSUE_DRAFTS", help="Output directory for issue drafts.")
    parser.add_argument("--status", default="", help="Only export tasks with this status, for example Ready.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    input_dir = (root / args.input).resolve()
    output_dir = (root / args.output).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    tasks: list[Task] = []
    for path in sorted(input_dir.rglob("*.md")):
        tasks.extend(parse_tasks(path))

    exported = 0
    for task in tasks:
        if args.status and task.metadata.get("Status") != args.status:
            continue
        output_path = output_dir / safe_filename(task)
        output_path.write_text(issue_body(task, root), encoding="utf-8")
        exported += 1

    print(f"Exported {exported} issue draft(s) to {output_dir.relative_to(root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

