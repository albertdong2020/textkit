from typing import List, Sequence, TypeVar

T = TypeVar("T")


def chunk(items: Sequence[T], size: int) -> List[List[T]]:
    """把序列按 size 切块，最后一块可以不满。

    >>> chunk([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    """
    if size <= 0:
        raise ValueError("size must be positive")
    result = []
    for start in range(0, len(items) - size + 1, size):
        result.append(list(items[start : start + size]))
    return result


def dedupe(items: Sequence[T]) -> List[T]:
    """去重并保持原有顺序。"""
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out
