# 226. Invert Binary Tree
#
# Given the root of a binary tree, invert the tree, and return its root.

from collections import deque

from problems.core.tree import TreeNode


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        queue = deque([root])
        visited = set()

        while queue:
            node = queue.popleft()

            if node is None or node in visited:
                continue

            visited.add(node)

            node.left, node.right = node.right, node.left

            for child in (node.left, node.right):
                if child is not None and child not in visited:
                    queue.append(child)

        return root
