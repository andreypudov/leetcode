import unittest

from problems.problem_119 import Solution


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_getRow(self) -> None:
        self.assertEqual(self.solution.getRow(3), [1, 3, 3, 1])
        self.assertEqual(self.solution.getRow(0), [1])
        self.assertEqual(self.solution.getRow(1), [1, 1])
