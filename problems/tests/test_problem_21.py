import unittest
from typing import List

from problems.helpers.list import ListHelper
from problems.problem_21 import Solution


class TestCase(unittest.TestCase):
    def __init__(self, *args, **kwargs):
        super(TestCase, self).__init__(*args, **kwargs)
        self.solution = Solution()

    def test_mergeTwoLists(self):
        self.__mergeTwoLists([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4])
        self.__mergeTwoLists([], [], [])
        self.__mergeTwoLists([], [0], [0])

    def __mergeTwoLists(
        self, l1: List[int], l2: List[int], expected: List[int]
    ):
        helper = ListHelper()

        list1 = helper.make_list(l1)
        list2 = helper.make_list(l2)

        expected_list = helper.make_list(expected)
        actual = self.solution.mergeTwoLists(list1, list2)

        self.assertTrue(helper.compare_lists(expected_list, actual))
