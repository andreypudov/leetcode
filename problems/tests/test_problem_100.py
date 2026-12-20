import unittest
from typing import List, Optional

from problems.helpers.tree import TreeHelper
from problems.problem_100 import Solution


class TestCase(unittest.TestCase):
    def __init__(self, *args, **kwargs):
        super(TestCase, self).__init__(*args, **kwargs)
        self.solution = Solution()

    def test_isSameTree(self):
        self.assertTrue(self.__isSameTree([1, 2, 3], [1, 2, 3]))
        self.assertFalse(self.__isSameTree([1, 2], [1, None, 2]))

    def __isSameTree(self, p: List[Optional[int]], q: List[Optional[int]]):
        helper = TreeHelper()

        tree_p = helper.make_tree(p)
        tree_q = helper.make_tree(q)

        return self.solution.isSameTree(tree_p, tree_q)
