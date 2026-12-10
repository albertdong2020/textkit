import pytest

from textkit.timeparse import format_duration


def test_hours_and_minutes():
    assert format_duration(5400) == "1h30m"


def test_seconds_only():
    assert format_duration(45) == "45s"


def test_all_units():
    assert format_duration(3661) == "1h1m1s"


def test_hours_only_omits_zero_units():
    assert format_duration(3600) == "1h"


def test_zero_seconds():
    assert format_duration(0) == "0s"


def test_minutes_and_seconds_no_hours():
    assert format_duration(125) == "2m5s"


def test_minutes_skip_zero_seconds():
    assert format_duration(120) == "2m"


def test_hours_and_seconds_skip_zero_minutes():
    assert format_duration(3605) == "1h5s"


def test_large_value():
    assert format_duration(100 * 3600 + 59) == "100h59s"


def test_negative_raises():
    with pytest.raises(ValueError):
        format_duration(-1)
