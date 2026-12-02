# Study-Planner

Study Planner is a Python command-line project for planning study time around assignment deadlines.

## Usage

From the project folder, run these commands with Python 3.12 or later and uv installed.

~~~powershell
uv run study-planner --help
uv run study-planner list examples/assignments.json
~~~

The first command shows the available commands. The second lists the sample assignments in due-date order, with the estimated minutes remaining next to each title.

To list your own assignments, copy the example JSON file and edit the entries. Each assignment needs a title, a due date in YYYY-MM-DD format, and a positive whole number of minutes remaining. Pass your file's path to the list command.
