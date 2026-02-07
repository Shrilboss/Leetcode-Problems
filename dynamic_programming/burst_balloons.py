"""
Problem: Burst Balloons
LeetCode #312
Interval DP
"""

from functools import lru_cache

def maxCoins(nums):
    nums = [1] + nums + [1]
    n = len(nums)

    @lru_cache(None)
    def dp(left, right):
        if left + 1 == right:
            return 0

        res = 0
        for i in range(left + 1, right):
            res = max(res,
                      nums[left] * nums[i] * nums[right]
                      + dp(left, i)
                      + dp(i, right))
        return res

    return dp(0, n - 1)


# Time: O(n^3)
# Space: O(n^2)
