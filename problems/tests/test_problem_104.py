import unittest
from typing import List, Optional

from problems.helpers.tree import TreeHelper
from problems.problem_104 import Solution


class TestCase(unittest.TestCase):
    def __init__(self, *args, **kwargs):
        super(TestCase, self).__init__(*args, **kwargs)
        self.solution = Solution()

    def test_maxDepth(self):
        self.__maxDepth([3, 9, 20, None, None, 15, 7], 3)
        self.__maxDepth([1, None, 2], 2)

    def __maxDepth(self, root: List[Optional[int]], expected: int):
        helper = TreeHelper()

        tree = helper.make_tree(root)
        actual = self.solution.maxDepth(tree)

        self.assertEqual(expected, actual)
