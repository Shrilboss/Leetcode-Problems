"""
Problem: Longest Substring Without Repeating Characters
LeetCode #3
"""

def length_of_longest_substring(s: str) -> int:
    """
    Approach: Sliding Window + Hash Set
    """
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


# Time Complexity: O(n)
# Space Complexity: O(min(n, charset))
