import unittest
from typing import List, Optional

from problems.helpers.tree import TreeHelper
from problems.problem_226 import Solution


class TestCase(unittest.TestCase):
    def __init__(self, *args, **kwargs):
        super(TestCase, self).__init__(*args, **kwargs)
        self.solution = Solution()

    def test_invertTree(self):
        self.__invertTree([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1])
        self.__invertTree([2, 1, 3], [2, 3, 1])
        self.__invertTree([], [])

    def __invertTree(
        self, root: List[Optional[int]], expected: List[Optional[int]]
    ):
        helper = TreeHelper()

        tree = helper.make_tree(root)
        actual = helper.to_list(self.solution.invertTree(tree))

        self.assertEqual(expected, actual)
