import unittest

from problems.problem_5 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_twoSum(self) -> None:
        self.assertEqual(self.solution.longestPalindrome("babad"), "bab")
        self.assertEqual(self.solution.longestPalindrome("cbbd"), "bb")
