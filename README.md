# studylog

Log study sessions from the command line.

This is a practice project. It works, but it ships with a real bug and some missing features for you to handle the way a software team would.

## Set up

You need [uv](https://docs.astral.sh/uv/). It installs the right Python version for you.

```
uv sync
uv run studylog add "git branching" 45
uv run studylog list
uv run studylog week
```

Sessions are saved to `.studylog.json` in your home folder. Set `STUDYLOG_FILE` to use a different file.

## Commands

| Command | What it does |
| --- | --- |
| `studylog add TOPIC MINUTES [--date YYYY-MM-DD]` | Log a session (today unless you give a date) |
| `studylog list` | Show every session |
| `studylog week` | Show the total for the last 7 days, including today |
| `studylog stats` | Show the total time per topic, most time first |

## Check your work

```
uv run python scripts/check.py
```

This runs the same format, lint, type and test checks as CI. To fix formatting, run `uv run ruff format .`

See [CONTRIBUTING.md](CONTRIBUTING.md) for how changes get made here.
