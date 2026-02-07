"""
Problem: Koko Eating Bananas
LeetCode #875
Binary Search on Answer
"""

from typing import List
import math

def minEatingSpeed(piles: List[int], h: int) -> int:
    left, right = 1, max(piles)

    while left < right:
        mid = (left + right) // 2
        hours = sum(math.ceil(p / mid) for p in piles)

        if hours > h:
            left = mid + 1
        else:
            right = mid

    return left


# Time: O(n log m)
# Space: O(1)
