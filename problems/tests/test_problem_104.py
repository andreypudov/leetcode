import unittest

from problems.helpers.tree import TreeHelper
from problems.problem_104 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_maxDepth(self) -> None:
        self.__maxDepth([3, 9, 20, None, None, 15, 7], 3)
        self.__maxDepth([1, None, 2], 2)

    def __maxDepth(self, root: list[int | None], expected: int) -> None:
        helper = TreeHelper()

        tree = helper.make_tree(root)
        actual = self.solution.maxDepth(tree)

        self.assertEqual(expected, actual)
