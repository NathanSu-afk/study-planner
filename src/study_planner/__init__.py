import argparse
import json
from dataclasses import dataclass
from datetime import date, timedelta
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


def parse_date(value: str) -> date:
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError("expected a date in YYYY-MM-DD format")
    return parsed


def load_availability(path: Path) -> dict[date, int]:
    records = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(records, dict):
        raise ValueError("expected a JSON object mapping dates to available minutes")

    availability = {}
    for day, minutes in records.items():
        try:
            parsed = parse_date(day)
        except ValueError:
            raise ValueError(f"invalid availability date {day!r}; use YYYY-MM-DD") from None
        if type(minutes) is not int or minutes < 0:
            raise ValueError(f"available minutes for {day} must be a nonnegative whole number")
        availability[parsed] = minutes
    return availability


def main() -> None:
    from .schedule import make_schedule

    parser = argparse.ArgumentParser(description="Plan study time around assignment deadlines.")
    commands = parser.add_subparsers(required=True, dest="command")
    list_parser = commands.add_parser("list", help="List assignments by due date")
    list_parser.add_argument("file", type=Path, help="Path to a JSON assignment file")

    plan_parser = commands.add_parser("plan", help="Make a seven-day study plan")
    plan_parser.add_argument("file", type=Path, help="Path to a JSON assignment file")
    plan_parser.add_argument("availability", type=Path, help="Path to a JSON object of dates and available minutes")
    plan_parser.add_argument("--start", default=date.today().isoformat(), help="First day of the plan (YYYY-MM-DD, defaults to today)")
    args = parser.parse_args()

    command_parser = list_parser if args.command == "list" else plan_parser
    try:
        assignments = load_assignments(args.file)
    except (OSError, ValueError) as error:
        command_parser.error(f"{args.file}: {error}")

    if args.command == "list":
        if not assignments:
            print("No assignments.")
        for assignment in assignments:
            print(f"{assignment.due.isoformat()}  {assignment.minutes:>4} min  {assignment.title}")
        return

    try:
        start = parse_date(args.start)
        end = start + timedelta(days=6)
    except (ValueError, OverflowError):
        plan_parser.error("--start must be a YYYY-MM-DD date with six more days in range")

    try:
        availability = load_availability(args.availability)
    except (OSError, ValueError) as error:
        plan_parser.error(f"{args.availability}: {error}")

    plan = make_schedule(assignments, availability, start)
    print(f"Study plan: {start} through {end}")
    if not plan.blocks:
        print("No study blocks scheduled.")
    for block in plan.blocks:
        print(f"{block.day}  {block.minutes:>4} min  {block.assignment.title}")

    for assignment in plan.unfinished:
        if assignment.due < start:
            print(f"Overdue: {assignment.title} ({assignment.minutes} min left, due {assignment.due})")
        elif assignment.due <= end:
            print(f"Shortfall: {assignment.title} ({assignment.minutes} min unscheduled by {assignment.due})")
        else:
            print(f"After this week: {assignment.title} ({assignment.minutes} min left, due {assignment.due})")
