import pytest

from textkit.timeparse import parse_duration


def test_seconds_only():
    assert parse_duration("45s") == 45


def test_hours_and_minutes():
    assert parse_duration("1h30m") == 5400


def test_invalid():
    with pytest.raises(ValueError):
        parse_duration("abc")


def test_minutes_only():
    assert parse_duration("2m") == 120
