from typing import Sequence


def mean(nums: Sequence[float]) -> float:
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


def mode(nums: Sequence):
    """众数：返回出现次数最多的值；并列时返回在输入中首次出现最早的那个。空序列抛 ValueError。"""
    if not nums:
        raise ValueError("mode of empty sequence")
    counts = {}
    first = {}
    for i, x in enumerate(nums):
        counts[x] = counts.get(x, 0) + 1
        if x not in first:
            first[x] = i
    best = None
    for x in counts:
        if best is None:
            best = x
        elif counts[x] > counts[best] or (counts[x] == counts[best] and first[x] < first[best]):
            best = x
    return best
