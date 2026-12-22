import unittest

from problems.problem_4 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_findMedianSortedArrays(self) -> None:
        self.assertEqual(self.solution.findMedianSortedArrays([1, 3], [2]), 2.0)
        self.assertEqual(
            self.solution.findMedianSortedArrays([1, 2], [3, 4]), 2.5
        )
