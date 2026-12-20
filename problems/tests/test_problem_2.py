import unittest
from typing import List

from problems.helpers.list import ListHelper
from problems.problem_2 import Solution


class TestCase(unittest.TestCase):
    def __init__(self, *args, **kwargs):
        super(TestCase, self).__init__(*args, **kwargs)
        self.solution = Solution()

    def test_addTwoNumbers(self):
        self.__add_two_numbers([2, 4, 3], [5, 6, 4], [7, 0, 8])
        self.__add_two_numbers([0], [0], [0])
        self.__add_two_numbers(
            [9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]
        )

    def __add_two_numbers(
        self, l1: List[int], l2: List[int], expected: List[int]
    ):
        helper = ListHelper()

        list1 = helper.make_list(l1)
        list2 = helper.make_list(l2)

        expected_list = helper.make_list(expected)
        actual = self.solution.addTwoNumbers(list1, list2)

        self.assertTrue(helper.compare_lists(expected_list, actual))
