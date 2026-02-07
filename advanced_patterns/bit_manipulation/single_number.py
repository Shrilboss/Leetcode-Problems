"""
Problem: Single Number
LeetCode #136
"""

from typing import List

def single_number(nums: List[int]) -> int:
    ans = 0
    for n in nums:
        ans ^= n
    return ans

# Time: O(n)
# Space: O(1)
