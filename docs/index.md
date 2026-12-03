---
title: Study Planner
---

Study Planner turns your homework deadlines and available study time into a seven-day schedule. It gives earlier deadlines priority, splits longer assignments across days, and flags work that won't fit by its due date.

## Try the sample schedule

With Git, Python 3.12 or later, and uv installed, run:

~~~powershell
git clone https://github.com/NathanSu-afk/study-planner.git
cd study-planner
uv run study-planner plan examples/assignments.json examples/availability.json --start 2026-12-02
~~~

The sample schedules 135 minutes for the data science lab and flags a 105-minute shortfall by December 4. The fixed start date keeps the example reproducible.

To see the deadlines without creating a schedule, run:

~~~powershell
uv run study-planner list examples/assignments.json
~~~

## Plan your own week

Copy the example files and replace the sample data. For each assignment, enter its title, due date in YYYY-MM-DD format, and estimated minutes remaining. In the availability file, enter the dates you can study and how many minutes you have on each date. Dates you leave out count as zero available minutes.

~~~powershell
uv run study-planner plan my-assignments.json my-availability.json
~~~

The plan starts today by default. You can use --start to choose a different date.

[Source code and installation instructions](https://github.com/NathanSu-afk/study-planner)
