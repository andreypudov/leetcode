import unittest

from problems.problem_125 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_isPalindrome(self) -> None:
        self.assertTrue(
            self.solution.isPalindrome("A man, a plan, a canal: Panama")
        )
        self.assertTrue(self.solution.isPalindrome(" "))
        self.assertFalse(self.solution.isPalindrome("race a car"))
