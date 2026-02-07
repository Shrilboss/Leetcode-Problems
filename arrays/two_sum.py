"""
Problem: Two Sum
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

LeetCode #1
"""

from typing import List

def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Optimized Approach: Hash Map
    
    We store numbers we've seen so far and check if (target - num) exists.
    """
    seen = {}  # number -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []


# Time Complexity: O(n)
# Space Complexity: O(n)