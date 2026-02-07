"""
String Manipulation Patterns
"""

from collections import Counter


"""
-----------------------------------
1. Valid Anagram
LeetCode #242
-----------------------------------
"""

def isAnagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)

# Time: O(n)
# Space: O(1) if charset fixed


"""
-----------------------------------
2. Group Anagrams
LeetCode #49
-----------------------------------
"""

def groupAnagrams(strs):
    groups = {}

    for s in strs:
        key = tuple(sorted(s))
        groups.setdefault(key, []).append(s)

    return list(groups.values())

# Time: O(n * k log k)
# Space: O(nk)


"""
-----------------------------------
3. Longest Palindromic Substring
LeetCode #5
-----------------------------------
"""

def longestPalindrome(s: str) -> str:
    res = ""

    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return s[l+1:r]

    for i in range(len(s)):
        res = max(res, expand(i, i), expand(i, i+1), key=len)

    return res

# Time: O(n^2)
# Space: O(1)
