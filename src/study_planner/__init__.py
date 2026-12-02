import argparse
import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Assignment:
    title: str
    due: date
    minutes: int


def load_assignments(path: Path) -> list[Assignment]:
    records = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(records, list):
        raise ValueError("expected a JSON array of assignments")

    assignments = []
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"assignment {index} must be an object")
        title = record.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"assignment {index} needs a non-empty title")
        due = record.get("due")
        try:
            due_date = date.fromisoformat(due)
        except (TypeError, ValueError):
            raise ValueError(f"assignment {index} needs a due date in YYYY-MM-DD format") from None
        if due != due_date.isoformat():
            raise ValueError(f"assignment {index} needs a due date in YYYY-MM-DD format")
        minutes = record.get("minutes")
        if type(minutes) is not int or minutes <= 0:
            raise ValueError(f"assignment {index} needs a positive whole number of minutes")
        assignments.append(Assignment(title.strip(), due_date, minutes))

    return sorted(assignments, key=lambda assignment: assignment.due)


def main() -> None:
    parser = argparse.ArgumentParser(description="Plan study time around assignment deadlines.")
    commands = parser.add_subparsers(required=True, dest="command")
    list_parser = commands.add_parser("list", help="List assignments by due date")
    list_parser.add_argument("file", type=Path, help="Path to a JSON assignment file")
    args = parser.parse_args()

    try:
        assignments = load_assignments(args.file)
    except (OSError, ValueError) as error:
        list_parser.error(f"{args.file}: {error}")

    if not assignments:
        print("No assignments.")
    for assignment in assignments:
        print(f"{assignment.due.isoformat()}  {assignment.minutes:>4} min  {assignment.title}")
