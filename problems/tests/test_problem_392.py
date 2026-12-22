import unittest

from problems.problem_392 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_isSubsequence(self) -> None:
        self.assertTrue(self.solution.isSubsequence("abc", "ahbgdc"))
        self.assertFalse(self.solution.isSubsequence("axc", "ahbgdc"))
