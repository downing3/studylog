from pathlib import Path

import pytest

from studylog.cli import main


@pytest.fixture(autouse=True)
def temporary_log(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Point every test at its own empty file, never at your real log."""
    monkeypatch.setenv("STUDYLOG_FILE", str(tmp_path / "log.json"))


def test_add_then_list(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["add", "git", "90", "--date", "2026-03-15"]) == 0
    assert main(["list"]) == 0
    assert "2026-03-15  git  1h 30m" in capsys.readouterr().out


def test_list_when_empty(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["list"]) == 0
    assert (
        capsys.readouterr().out == "No sessions logged yet. Try: studylog add git 30\n"
    )


def test_week_counts_a_session_logged_today(
    capsys: pytest.CaptureFixture[str],
) -> None:
    main(["add", "git", "30"])
    main(["week"])
    assert "Last 7 days: 30m" in capsys.readouterr().out


def test_add_reports_invalid_minutes(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["add", "git", "0"]) == 2
    assert "error: minutes must be greater than 0" in capsys.readouterr().err


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        main(["--version"])
    assert "studylog 0.1.0" in capsys.readouterr().out


def test_stats_prints_the_total_for_each_topic(
    capsys: pytest.CaptureFixture[str],
) -> None:
    main(["add", "python", "90"])
    main(["add", "python", "45"])
    capsys.readouterr()  # Discard what "add" printed.
    assert main(["stats"]) == 0
    assert capsys.readouterr().out == "python  2h 15m\n"


def test_stats_when_empty(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["stats"]) == 0
    assert (
        capsys.readouterr().out == "No sessions logged yet. Try: studylog add git 30\n"
    )
