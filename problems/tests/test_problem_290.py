import unittest

from problems.problem_290 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_wordPattern(self) -> None:
        self.assertTrue(self.solution.wordPattern("abba", "dog cat cat dog"))
        self.assertFalse(self.solution.wordPattern("abba", "dog cat cat fish"))
        self.assertFalse(self.solution.wordPattern("aaaa", "dog cat cat dog"))
        self.assertFalse(self.solution.wordPattern("aaa", "aa aa aa aa"))
