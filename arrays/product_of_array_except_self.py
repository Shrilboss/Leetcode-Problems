"""
Problem: Product of Array Except Self
LeetCode #238
"""

from typing import List

def product_except_self(nums: List[int]) -> List[int]:
    """
    Approach: Prefix and Suffix Products
    No division allowed.
    """
    n = len(nums)
    result = [1] * n

    # Prefix products
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Suffix products
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


# Time Complexity: O(n)
# Space Complexity: O(1) extra (excluding output)
