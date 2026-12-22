import unittest

from problems.problem_20 import Solution as Solution1
from problems.problem_20_2 import Solution as Solution2


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution_1 = Solution1()
        self.solution_2 = Solution2()

    def test_threeSumClosest(self) -> None:
        for solution in [self.solution_1, self.solution_2]:
            self.assertTrue(solution.isValid("()"))
            self.assertTrue(solution.isValid("()[]{}"))
            self.assertFalse(solution.isValid("(]"))
            self.assertTrue(solution.isValid("([])"))
            self.assertFalse(solution.isValid("]"))
            self.assertFalse(solution.isValid("[]]"))
