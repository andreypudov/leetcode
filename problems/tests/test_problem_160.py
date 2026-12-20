import unittest
from typing import List

from problems.helpers.list import ListHelper
from problems.problem_160 import Solution


class TestCase(unittest.TestCase):
    def __init__(self, *args, **kwargs):
        super(TestCase, self).__init__(*args, **kwargs)
        self.solution = Solution()

    def test_getIntersectionNode(self):
        self.getIntersectionNode(
            [4, 1, 8, 4, 5], [5, 6, 1, 8, 4, 5], [1, 8, 4, 5]
        )
        self.getIntersectionNode([1, 9, 1, 2, 4], [3, 2, 4], [2, 4])
        self.getIntersectionNode([2, 6, 4], [1, 5], [])

    def getIntersectionNode(
        self, head_a: List[int], head_b: List[int], expected: List[int]
    ):
        helper = ListHelper()

        list_a = helper.make_list(head_a)
        list_b = helper.make_list(head_b)
        assert list_a is not None and list_b is not None

        expected_list = helper.make_list(expected)
        actual = self.solution.getIntersectionNode(list_a, list_b)

        self.assertTrue(helper.compare_lists(expected_list, actual))
