from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import date, timedelta

from . import Assignment


@dataclass(frozen=True)
class StudyBlock:
    day: date
    assignment: Assignment
    minutes: int


@dataclass(frozen=True)
class StudyPlan:
    blocks: list[StudyBlock]
    unfinished: list[Assignment]


def make_schedule(
    assignments: Sequence[Assignment],
    availability: Mapping[date, int],
    start: date,
) -> StudyPlan:
    """Allocate seven days of study time in deadline order, including due dates."""
    days = [start + timedelta(days=offset) for offset in range(7)]
    free_minutes = {day: availability.get(day, 0) for day in days}
    blocks = []
    unfinished = []

    for assignment in sorted(assignments, key=lambda item: item.due):
        remaining = assignment.minutes
        for day in days:
            if day > assignment.due or remaining == 0:
                break
            minutes = min(remaining, free_minutes[day])
            if minutes > 0:
                blocks.append(StudyBlock(day, assignment, minutes))
                free_minutes[day] -= minutes
                remaining -= minutes
        if remaining > 0:
            unfinished.append(replace(assignment, minutes=remaining))

    return StudyPlan(sorted(blocks, key=lambda block: block.day), unfinished)
