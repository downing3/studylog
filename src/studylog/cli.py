"""Command-line interface: parse arguments, call the logic, print the result."""

import argparse
import sys
from collections.abc import Sequence
from datetime import date
from importlib.metadata import version

from studylog import storage
from studylog.sessions import (
    Session,
    format_minutes,
    last_seven_days,
    minutes_by_topic,
    total_minutes,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="studylog", description="Log study sessions from the command line."
    )
    parser.add_argument(
        "--version", action="version", version=f"studylog {version('studylog')}"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="log a study session")
    add.add_argument("topic")
    add.add_argument("minutes", type=int)
    add.add_argument(
        "--date",
        type=date.fromisoformat,
        default=None,
        help="day of the session as YYYY-MM-DD (default: today)",
    )

    commands.add_parser("list", help="show every session")
    commands.add_parser("week", help="show the total for the last 7 days")
    commands.add_parser("stats", help="show the total time per topic")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    path = storage.default_path()
    sessions = storage.load(path)

    if args.command == "add":
        try:
            session = Session(args.topic, args.minutes, args.date or date.today())
        except ValueError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        storage.save(path, [*sessions, session])
        print(f"Logged {format_minutes(session.minutes)} of {session.topic}")
    elif args.command == "list":
        if not sessions:
            print("No sessions logged yet. Try: studylog add git 30")
        for session in sorted(sessions, key=lambda s: s.day):
            print(f"{session.day}  {session.topic}  {format_minutes(session.minutes)}")
    elif args.command == "week":
        recent = last_seven_days(sessions, date.today())
        print(f"Last 7 days: {format_minutes(total_minutes(recent))}")
    elif args.command == "stats":
        if not sessions:
            print("No sessions logged yet. Try: studylog add git 30")
        for topic, minutes in minutes_by_topic(sessions):
            print(f"{topic}  {format_minutes(minutes)}")
    return 0
