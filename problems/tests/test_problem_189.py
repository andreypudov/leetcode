import unittest

from problems.problem_189 import Solution as Solution1
from problems.problem_189_2 import Solution as Solution2


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.solution_1 = Solution1()
        self.solution_2 = Solution2()

    def test_rotate(self) -> None:
        for solution in [self.solution_1, self.solution_2]:
            self.__test_case(solution, [1, 2, 3, 4], 1, [4, 1, 2, 3])
            self.__test_case(
                solution, [1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4]
            )
            self.__test_case(solution, [-1, -100, 3, 99], 2, [3, 99, -1, -100])

    def __test_case(
        self,
        solution: Solution1 | Solution2,
        nums: list[int],
        k: int,
        result: list[int],
    ) -> None:
        solution.rotate(nums, k)
        self.assertEqual(nums, result)
