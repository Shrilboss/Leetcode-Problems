"""
Problem: Permutations
LeetCode #46
"""

from typing import List


def permute(nums: List[int]) -> List[List[int]]:
    res = []

    def backtrack(path, used):
        if len(path) == len(nums):
            res.append(path[:])
            return

        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack(path, used)
            path.pop()
            used[i] = False

    backtrack([], [False]*len(nums))
    return res

# Time: O(n!)
# Space: O(n)
