"""
Problem: 0/1 Knapsack
Classic DP
"""

def knapsack(weights, values, W):
    n = len(weights)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for cap in range(W + 1):
            dp[i][cap] = dp[i - 1][cap]
            if cap >= w:
                dp[i][cap] = max(dp[i][cap], dp[i - 1][cap - w] + v)

    return dp[n][W]


# Time: O(nW)
# Space: O(nW)

"""
Problem: 0/1 Knapsack (Space Optimized)
"""

def knapsack_optimized(weights, values, W):
    dp = [0] * (W + 1)

    for w, v in zip(weights, values):
        for cap in range(W, w - 1, -1):
            dp[cap] = max(dp[cap], dp[cap - w] + v)

    return dp[W]


# Time: O(nW)
# Space: O(W)
