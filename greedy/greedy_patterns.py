"""
Greedy Algorithm Core Patterns
"""

from typing import List


"""
-----------------------------------
1. Best Time to Buy and Sell Stock
LeetCode #121
-----------------------------------
"""

def maxProfit(prices: List[int]) -> int:
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)

    return max_profit

# Time: O(n)
# Space: O(1)


"""
-----------------------------------
2. Jump Game
LeetCode #55
-----------------------------------
"""

def canJump(nums: List[int]) -> bool:
    reach = 0

    for i, num in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + num)

    return True

# Time: O(n)
# Space: O(1)


"""
-----------------------------------
3. Merge Intervals
LeetCode #56
-----------------------------------
"""

def merge(intervals: List[List[int]]) -> List[List[int]]:
    intervals.sort()
    merged = [intervals[0]]

    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])

    return merged

# Time: O(n log n)
# Space: O(n)


"""
-----------------------------------
4. Partition Labels
LeetCode #763
-----------------------------------
"""

def partitionLabels(s: str) -> List[int]:
    last = {c: i for i, c in enumerate(s)}
    res = []
    size = end = 0

    for i, c in enumerate(s):
        end = max(end, last[c])
        size += 1
        if i == end:
            res.append(size)
            size = 0

    return res

# Time: O(n)
# Space: O(1)
