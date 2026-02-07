"""
Problem: Partition Array Into Two Equal Sum Subsets (Meet in the Middle variant)
Related to LeetCode #416
"""

from itertools import combinations

def can_partition(nums):
    n = len(nums)
    half = n // 2
    left, right = nums[:half], nums[half:]

    left_sums = set(sum(comb) for i in range(len(left)+1) for comb in combinations(left, i))
    right_sums = set(sum(comb) for i in range(len(right)+1) for comb in combinations(right, i))

    total = sum(nums)
    if total % 2:
        return False

    target = total // 2
    for s in left_sums:
        if target - s in right_sums:
            return True
    return False


# Time: O(2^(n/2))
# Space: O(2^(n/2))
