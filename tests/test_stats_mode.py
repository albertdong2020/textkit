import pytest

from textkit.stats import mode


def test_mode_basic():
    assert mode([1, 2, 2, 3]) == 2


def test_mode_tie_returns_first_occurring():
    assert mode(["b", "a", "a", "b"]) == "b"


def test_mode_tie_first_occurrence_not_first_to_reach_count():
    # "a" 先数到 2 次，但 "x" 在输入中首次出现更早，应返回 "x"
    assert mode(["x", "a", "a", "x"]) == "x"


def test_mode_single_element():
    assert mode([7]) == 7


def test_mode_all_distinct_returns_first():
    assert mode([5, 3, 9]) == 5


def test_mode_empty_raises():
    with pytest.raises(ValueError):
        mode([])
