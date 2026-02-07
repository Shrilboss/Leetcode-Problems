"""
Problem: Coin Change
LeetCode #322
"""

from typing import List

def coinChange(coins: List[int], amount: int) -> int:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1


# Time: O(n * amount)
# Space: O(amount)

"""
Problem: Coin Change (Top-Down Memo)
"""

from functools import lru_cache

def coinChange(coins, amount):

    @lru_cache(None)
    def dfs(rem):
        if rem < 0:
            return float('inf')
        if rem == 0:
            return 0
        return min(dfs(rem - c) + 1 for c in coins)

    ans = dfs(amount)
    return ans if ans != float('inf') else -1


# Time: O(n * amount)
# Space: O(amount) recursion + memo
