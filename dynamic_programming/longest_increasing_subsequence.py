"""
Problem: Longest Increasing Subsequence
LeetCode #300
DP + Binary Search
"""

import bisect
from typing import List

def lengthOfLIS(nums: List[int]) -> int:
    tails = []

    for num in nums:
        idx = bisect.bisect_left(tails, num)
        if idx == len(tails):
            tails.append(num)
        else:
            tails[idx] = num

    return len(tails)


# Time: O(n log n)
# Space: O(n)
