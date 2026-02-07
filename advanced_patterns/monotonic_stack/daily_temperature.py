"""
Problem: Daily Temperatures
LeetCode #739
"""

from typing import List

def daily_temperatures(temps: List[int]) -> List[int]:
    stack = []  # stores indices
    res = [0] * len(temps)

    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            prev = stack.pop()
            res[prev] = i - prev
        stack.append(i)

    return res

# Time: O(n)
# Space: O(n)
