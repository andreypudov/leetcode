import unittest

from problems.problem_14 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_longestCommonPrefix(self) -> None:
        self.assertEqual(
            self.solution.longestCommonPrefix(["flower", "flow", "flight"]),
            "fl",
        )
        self.assertEqual(
            self.solution.longestCommonPrefix(["dog", "racecar", "car"]), ""
        )
