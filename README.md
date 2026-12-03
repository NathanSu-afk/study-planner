# Study-Planner

Study Planner is a Python command-line project for planning study time around assignment deadlines.

## Install from GitHub

With Python 3.12 or later and uv installed, run these commands in a terminal. The first two commands create a folder for trying Study Planner. If you already have a uv project, start with the uv add command.

~~~powershell
mkdir study-planner-demo
cd study-planner-demo
uv init --python 3.12
uv add "git+https://github.com/NathanSu-afk/study-planner.git"
uv run study-planner --help
~~~

After installation, pass the paths to your own JSON files to the list or plan command. The [sample files](https://github.com/NathanSu-afk/study-planner/tree/main/examples) are available on GitHub. The commands below that use the examples folder assume you are running from a clone of the repository.

## Usage

From the project folder, run these commands with Python 3.12 or later and uv installed.

~~~powershell
uv run study-planner --help
uv run study-planner list examples/assignments.json
~~~

The first command shows the available commands. The second lists the sample assignments in due-date order, with the estimated minutes remaining next to each title.

To list your own assignments, copy the example JSON file and edit the entries. Each assignment needs a title, a due date in YYYY-MM-DD format, and a positive whole number of minutes remaining. Pass your file's path to the list command.

### Plan your week

Run the planner with the sample assignments and study availability.

~~~powershell
uv run study-planner plan examples/assignments.json examples/availability.json --start 2026-12-02
~~~

This prints a seven-day schedule. The example schedules 135 minutes for the data science lab and reports that 105 minutes still won't fit by its due date. The fixed start date makes the sample work even after the sample deadlines have passed.

For your own plan, copy both example files and replace their contents with your assignments and availability. In the availability file, each key is a date in YYYY-MM-DD format and each value is the number of minutes you can study on that date. Dates you leave out have zero available minutes. The planner counts study time on the due date itself.

~~~powershell
uv run study-planner plan my-assignments.json my-availability.json
~~~

The plan starts today unless you pass a date with the --start option.
