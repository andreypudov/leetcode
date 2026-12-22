import unittest

from problems.problem_9 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_findMedianSortedArrays(self) -> None:
        self.assertTrue(self.solution.isPalindrome(121))
        self.assertFalse(self.solution.isPalindrome(-121))
        self.assertFalse(self.solution.isPalindrome(10))
