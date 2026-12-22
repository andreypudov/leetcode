from collections import deque
from collections.abc import Sequence

from problems.core.tree import TreeNode


class TreeHelper:
    def make_tree(self, array: Sequence[int | None]) -> TreeNode | None:
        if len(array) == 0 or array[0] is None:
            return None

        root = TreeNode(array[0])
        queue = deque([root])
        index = 1

        while queue and index < len(array):
            current = queue.popleft()

            if index < len(array):
                value = array[index]
                if value is not None:
                    current.left = TreeNode(value)
                    queue.append(current.left)
            index += 1

            if index < len(array):
                value = array[index]
                if value is not None:
                    current.right = TreeNode(value)
                    queue.append(current.right)
            index += 1

        return root

    def compare_trees(self, t1: TreeNode | None, t2: TreeNode | None) -> bool:
        if not t1 and not t2:
            return True
        if not t1 or not t2:
            return False
        if t1.val != t2.val:
            return False

        return self.compare_trees(t1.left, t2.left) and self.compare_trees(
            t1.right, t2.right
        )

    def to_list(self, head: TreeNode | None) -> list[int | None]:
        if not head:
            return []

        result: list[int | None] = []
        queue: deque[TreeNode | None] = deque([head])

        while queue:
            node = queue.popleft()
            if node:
                result.append(node.val)
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append(None)

        while result and result[-1] is None:
            result.pop()

        return result

    def to_string(self, head: TreeNode | None) -> str:
        return str(self.to_list(head))

    def print_tree(self, t1: TreeNode | None) -> None:
        print(self.to_string(t1))
