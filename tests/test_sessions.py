from datetime import date

import pytest

from studylog.sessions import (
    Session,
    format_minutes,
    last_seven_days,
    minutes_by_topic,
    total_minutes,
)

TODAY = date(2026, 3, 15)


@pytest.mark.parametrize(
    ("minutes", "expected"), [(45, "45m"), (60, "1h 0m"), (90, "1h 30m")]
)
def test_format_minutes(minutes: int, expected: str) -> None:
    assert format_minutes(minutes) == expected


def test_total_minutes_adds_every_session() -> None:
    sessions = [Session("git", 30, TODAY), Session("python", 45, TODAY)]
    assert total_minutes(sessions) == 75


def test_last_seven_days_drops_old_sessions() -> None:
    recent = Session("git", 30, date(2026, 3, 14))
    old = Session("python", 45, date(2026, 2, 1))
    assert last_seven_days([recent, old], TODAY) == [recent]


def test_last_seven_days_covers_exactly_seven_days() -> None:
    first_day = Session("git", 60, date(2026, 3, 9))
    too_old = Session("git", 60, date(2026, 3, 8))
    assert last_seven_days([first_day, too_old], TODAY) == [first_day]


@pytest.mark.parametrize("minutes", [0, -5])
def test_session_rejects_minutes_that_are_not_positive(minutes: int) -> None:
    with pytest.raises(ValueError, match="greater than 0"):
        Session("git", minutes, TODAY)


def test_session_rejects_blank_topic() -> None:
    with pytest.raises(ValueError, match="topic"):
        Session("  ", 30, TODAY)


def test_minutes_by_topic_adds_sessions_on_the_same_topic() -> None:
    sessions = [Session("python", 90, TODAY), Session("python", 45, TODAY)]
    assert minutes_by_topic(sessions) == [("python", 135)]


def test_minutes_by_topic_puts_most_time_first() -> None:
    sessions = [
        Session("algebra", 30, TODAY),
        Session("python", 90, TODAY),
        Session("git", 60, TODAY),
    ]
    assert minutes_by_topic(sessions) == [("python", 90), ("git", 60), ("algebra", 30)]


def test_minutes_by_topic_ignores_case() -> None:
    sessions = [Session("Git", 30, TODAY), Session("git", 45, TODAY)]
    assert minutes_by_topic(sessions) == [("git", 75)]


def test_minutes_by_topic_ignores_outer_spaces() -> None:
    sessions = [Session(" git", 30, TODAY), Session("git", 45, TODAY)]
    assert minutes_by_topic(sessions) == [("git", 75)]


def test_minutes_by_topic_sorts_equal_times_alphabetically() -> None:
    sessions = [Session("python", 60, TODAY), Session("git", 60, TODAY)]
    assert minutes_by_topic(sessions) == [("git", 60), ("python", 60)]
