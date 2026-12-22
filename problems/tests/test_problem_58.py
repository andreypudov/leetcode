import unittest

from problems.problem_58 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_lengthOfLastWord(self) -> None:
        self.assertEqual(self.solution.lengthOfLastWord("Hello World"), 5)
        self.assertEqual(
            self.solution.lengthOfLastWord("   fly me   to   the moon  "), 4
        )
        self.assertEqual(
            self.solution.lengthOfLastWord("luffy is still joyboy"), 6
        )
