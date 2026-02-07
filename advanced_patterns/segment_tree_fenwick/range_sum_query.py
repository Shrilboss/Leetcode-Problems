"""
Problem: Range Sum Query - Mutable
LeetCode #307
Using Fenwick Tree (Binary Indexed Tree)
"""

class NumArray:
    def __init__(self, nums):
        self.n = len(nums)
        self.bit = [0] * (self.n + 1)
        self.arr = nums[:]

        for i in range(self.n):
            self._update_bit(i + 1, nums[i])

    def _update_bit(self, i, delta):
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i

    def update(self, index: int, val: int) -> None:
        delta = val - self.arr[index]
        self.arr[index] = val
        self._update_bit(index + 1, delta)

    def prefix_sum(self, i):
        s = 0
        while i > 0:
            s += self.bit[i]
            i -= i & -i
        return s

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix_sum(right + 1) - self.prefix_sum(left)


# Time: O(log n) per update/query
# Space: O(n)
