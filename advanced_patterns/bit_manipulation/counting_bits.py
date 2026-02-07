"""
Problem: Counting Bits
LeetCode #338
"""

def count_bits(n: int):
    res = [0] * (n + 1)
    for i in range(1, n + 1):
        res[i] = res[i >> 1] + (i & 1)
    return res

# Time: O(n)
# Space: O(n)
