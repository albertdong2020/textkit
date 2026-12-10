from typing import Sequence


def mean(nums: Sequence[float]) -> float:
    """返回序列的算术平均值（float）。

    空序列会抛出 ValueError。

    >>> mean([1, 2, 3, 4])
    2.5
    """
    if not nums:
        raise ValueError("mean of empty sequence")
    return sum(nums) / len(nums)


def median(nums: Sequence[float]) -> float:
    """中位数：偶数个时取中间两个的平均值。"""
    if not nums:
        raise ValueError("median of empty sequence")
    n = len(nums)
    mid = n // 2
    if n % 2 == 1:
        return nums[mid]
    return (nums[mid - 1] + nums[mid]) / 2
