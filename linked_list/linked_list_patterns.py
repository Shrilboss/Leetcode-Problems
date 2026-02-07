"""
Linked List Core Patterns
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


"""
-----------------------------------
1. Reverse Linked List
LeetCode #206
-----------------------------------
"""

def reverseList(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    curr = head

    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    return prev

# Time: O(n)
# Space: O(1)


"""
-----------------------------------
2. Detect Cycle (Floyd’s Algorithm)
LeetCode #141
-----------------------------------
"""

def hasCycle(head: Optional[ListNode]) -> bool:
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# Time: O(n)
# Space: O(1)


"""
-----------------------------------
3. Merge Two Sorted Lists
LeetCode #21
-----------------------------------
"""

def mergeTwoLists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy

    while l1 and l2:
        if l1.val < l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next

    tail.next = l1 or l2
    return dummy.next

# Time: O(n + m)
# Space: O(1)
