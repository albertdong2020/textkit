import pytest

from textkit.collections_utils import dedupe


def test_dedupe_empty_list_returns_empty_list():
    assert dedupe([]) == []


def test_dedupe_single_element():
    assert dedupe([7]) == [7]


def test_dedupe_all_duplicates_keeps_first_only():
    assert dedupe([5, 5, 5, 5]) == [5]


def test_dedupe_strings_keeps_order_and_first_occurrence():
    assert dedupe(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]


def test_dedupe_strings_is_case_sensitive():
    assert dedupe(["A", "a", "A"]) == ["A", "a"]


def test_dedupe_tuples_are_hashable_and_deduped():
    assert dedupe([(1, 2), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


def test_dedupe_unhashable_list_elements_raise_type_error():
    with pytest.raises(TypeError):
        dedupe([[1], [1]])


def test_dedupe_unhashable_element_raises_even_if_not_duplicated():
    # 第一个元素就是列表：set 的成员测试先对元素求哈希，所以直接报错
    with pytest.raises(TypeError):
        dedupe([[1, 2], [3, 4]])


def test_dedupe_unhashable_after_hashable_items_raises():
    with pytest.raises(TypeError):
        dedupe([1, 2, [3]])


def test_dedupe_equal_hash_values_are_treated_as_duplicates():
    # 1、True、1.0 哈希相等且 == 相等，所以只保留第一个
    assert dedupe([1, True, 1.0, 2]) == [1, 2]


def test_dedupe_returns_new_list_and_does_not_modify_input():
    original = [3, 3, 1]
    result = dedupe(original)
    assert result == [3, 1]
    assert result is not original
    assert original == [3, 3, 1]
