"""
Heap / Priority Queue Core Patterns
"""

import heapq
from typing import List
from collections import Counter


"""
-----------------------------------
1. Kth Largest Element in an Array
LeetCode #215
-----------------------------------
"""

def findKthLargest(nums: List[int], k: int) -> int:
    heap = nums[:k]
    heapq.heapify(heap)

    for num in nums[k:]:
        if num > heap[0]:
            heapq.heappushpop(heap, num)

    return heap[0]

# Time: O(n log k)
# Space: O(k)


"""
-----------------------------------
2. Top K Frequent Elements
LeetCode #347
-----------------------------------
"""

def topKFrequent(nums: List[int], k: int) -> List[int]:
    freq = Counter(nums)
    heap = []

    for num, f in freq.items():
        heapq.heappush(heap, (f, num))
        if len(heap) > k:
            heapq.heappop(heap)

    return [num for _, num in heap]

# Time: O(n log k)
# Space: O(n)


"""
-----------------------------------
3. Merge K Sorted Lists
LeetCode #23
-----------------------------------
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeKLists(lists: List[ListNode]) -> ListNode:
    heap = []

    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

    dummy = ListNode()
    curr = dummy

    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))

    return dummy.next

# Time: O(N log k)
# Space: O(k)


"""
-----------------------------------
4. Find Median from Data Stream
LeetCode #295
-----------------------------------
"""

class MedianFinder:

    def __init__(self):
        self.small = []  # max heap (invert values)
        self.large = []  # min heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2

# Time: O(log n) per insertion
# Space: O(n)
