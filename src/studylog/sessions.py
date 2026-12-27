"""Study sessions and the calculations we run on them. No file or screen access."""

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class Session:
    topic: str
    minutes: int
    day: date

    def __post_init__(self) -> None:
        if not self.topic.strip():
            raise ValueError("topic must not be empty")
        if self.minutes <= 0:
            raise ValueError("minutes must be greater than 0")


def total_minutes(sessions: list[Session]) -> int:
    return sum(session.minutes for session in sessions)


def minutes_by_topic(sessions: list[Session]) -> list[tuple[str, int]]:
    """Return (topic, minutes) pairs, most time first and ties alphabetical.

    Topics that differ only in case or outer spaces count as one, in lowercase.
    """
    totals: dict[str, int] = {}
    for session in sessions:
        topic = session.topic.strip().lower()
        totals[topic] = totals.get(topic, 0) + session.minutes
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))


def last_seven_days(sessions: list[Session], today: date) -> list[Session]:
    """Return sessions from the 7 days ending on, and including, today."""
    start = today - timedelta(days=6)
    return [session for session in sessions if start <= session.day <= today]


def format_minutes(minutes: int) -> str:
    """Format 90 as '1h 30m' and 45 as '45m'."""
    hours, rest = divmod(minutes, 60)
    return f"{hours}h {rest}m" if hours else f"{rest}m"
