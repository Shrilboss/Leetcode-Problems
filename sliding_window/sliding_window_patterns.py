"""
Sliding Window Core Patterns
"""

from collections import defaultdict


"""
-----------------------------------
1. Longest Substring Without Repeating Characters
LeetCode #3
-----------------------------------
"""

def lengthOfLongestSubstring(s: str) -> int:
    seen = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len

# Time: O(n)
# Space: O(min(n, charset))


"""
-----------------------------------
2. Minimum Window Substring
LeetCode #76
-----------------------------------
"""

def minWindow(s: str, t: str) -> str:
    need = defaultdict(int)
    for c in t:
        need[c] += 1

    missing = len(t)
    left = start = end = 0

    for right, char in enumerate(s, 1):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1

        if missing == 0:
            while left < right and need[s[left]] < 0:
                need[s[left]] += 1
                left += 1
            if end == 0 or right - left < end - start:
                start, end = left, right
            need[s[left]] += 1
            missing += 1
            left += 1

    return s[start:end]

# Time: O(n)
# Space: O(charset)
