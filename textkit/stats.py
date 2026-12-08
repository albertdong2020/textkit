from typing import Sequence


def mean(nums: Sequence[float]) -> float:
    if not nums:
        raise ValueError("mean of empty sequence")
    return sum(nums) / len(nums)


def median(nums: Sequence[float]) -> float:
    """中位数：偶数个时取中间两个的平均值。"""
    if not nums:
        raise ValueError("median of empty sequence")
    ordered = sorted(nums)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2
