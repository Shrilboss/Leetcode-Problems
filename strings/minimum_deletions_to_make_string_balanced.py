"""
Problem: Minimum Deletions to Make String Balanced
LeetCode #1653

A string is balanced if there is no 'b' before an 'a'.
We want the minimum deletions to achieve this.

This file shows MULTIPLE approaches, from brute intuition to optimal O(1) DP.
"""

# --------------------------------------------------
# Approach 1 — Prefix + Suffix Count (Two Pass)
# --------------------------------------------------
def minimum_deletions_prefix_suffix(s: str) -> int:
    n = len(s)
    
    # prefix_b[i] = number of 'b' before index i
    prefix_b = [0] * (n + 1)
    for i in range(n):
        prefix_b[i + 1] = prefix_b[i] + (s[i] == 'b')
    
    # suffix_a[i] = number of 'a' after index i
    suffix_a = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix_a[i] = suffix_a[i + 1] + (s[i] == 'a')
    
    # Try split point
    ans = float('inf')
    for i in range(n + 1):
        ans = min(ans, prefix_b[i] + suffix_a[i])
    
    return ans

# Time: O(n)
# Space: O(n)

# --------------------------------------------------
# Approach 2 — Stack Simulation
# --------------------------------------------------
def minimum_deletions_stack(s: str) -> int:
    stack = []
    deletions = 0

    for ch in s:
        if ch == 'b':
            stack.append('b')
        else:  # ch == 'a'
            if stack:
                # We must delete either this 'a' or a previous 'b'
                stack.pop()
                deletions += 1
    
    return deletions

# Time: O(n)
# Space: O(n)

# --------------------------------------------------
# Approach 3 — DP with O(n) space
# --------------------------------------------------
def minimum_deletions_dp(s: str) -> int:
    n = len(s)
    dp = [0] * (n + 1)
    b_count = 0

    for i in range(1, n + 1):
        if s[i - 1] == 'a':
            dp[i] = min(dp[i - 1] + 1, b_count)
        else:
            dp[i] = dp[i - 1]
            b_count += 1

    return dp[n]

# Time: O(n)
# Space: O(n)

# --------------------------------------------------
# Approach 4 — Optimized DP (O(1) space)
# --------------------------------------------------
def minimum_deletions_optimized(s: str) -> int:
    deletions = 0
    b_count = 0

    for ch in s:
        if ch == 'a':
            deletions = min(deletions + 1, b_count)
        else:  # ch == 'b'
            b_count += 1

    return deletions

# Time: O(n)
# Space: O(1)

"""
Key Learning:
This problem teaches how to convert a prefix/suffix counting idea
into a DP transition and then optimize it to constant space.

Pattern: "Minimum deletions to enforce order constraint"
Similar problems:
- Make parentheses valid
- Minimum removals for monotonic sequence
"""