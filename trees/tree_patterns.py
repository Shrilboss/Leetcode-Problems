"""
Tree Traversals + Core Patterns
"""

from typing import Optional
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


"""
-----------------------------------
1. DFS Traversals (Pre/In/Post)
-----------------------------------
"""

def inorder(root):
    return inorder(root.left) + [root.val] + inorder(root.right) if root else []

def preorder(root):
    return [root.val] + preorder(root.left) + preorder(root.right) if root else []

def postorder(root):
    return postorder(root.left) + postorder(root.right) + [root.val] if root else []


"""
-----------------------------------
2. Level Order Traversal (BFS)
LeetCode #102
-----------------------------------
"""

def levelOrder(root: Optional[TreeNode]):
    if not root:
        return []

    res, q = [], deque([root])

    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        res.append(level)

    return res

# Time: O(n)
# Space: O(n)


"""
-----------------------------------
3. Validate Binary Search Tree
LeetCode #98
-----------------------------------
"""

def isValidBST(root: Optional[TreeNode]) -> bool:
    def dfs(node, low, high):
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)

    return dfs(root, float('-inf'), float('inf'))

# Time: O(n)
# Space: O(h)


"""
-----------------------------------
4. Lowest Common Ancestor
LeetCode #236
-----------------------------------
"""

def lowestCommonAncestor(root, p, q):
    if not root or root == p or root == q:
        return root

    left = lowestCommonAncestor(root.left, p, q)
    right = lowestCommonAncestor(root.right, p, q)

    if left and right:
        return root
    return left or right

# Time: O(n)
# Space: O(h)
