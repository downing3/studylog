"""Read and write sessions as JSON."""

import json
import os
from datetime import date
from pathlib import Path

from studylog.sessions import Session


def default_path() -> Path:
    """Use STUDYLOG_FILE if it is set, otherwise a file in the home folder."""
    override = os.environ.get("STUDYLOG_FILE")
    return Path(override) if override else Path.home() / ".studylog.json"


def load(path: Path) -> list[Session]:
    if not path.exists():
        return []
    rows = json.loads(path.read_text(encoding="utf-8"))
    return [
        Session(row["topic"], row["minutes"], date.fromisoformat(row["day"]))
        for row in rows
    ]


def save(path: Path, sessions: list[Session]) -> None:
    rows = [
        {"topic": s.topic, "minutes": s.minutes, "day": s.day.isoformat()}
        for s in sessions
    ]
    path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
