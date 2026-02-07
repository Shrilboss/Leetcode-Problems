def subsets(nums):
    n = len(nums)
    res = []

    for mask in range(1 << n):
        subset = []
        for i in range(n):
            if mask & (1 << i):
                subset.append(nums[i])
        res.append(subset)

    return res

# Time: O(n * 2^n)
# Space: O(2^n)
