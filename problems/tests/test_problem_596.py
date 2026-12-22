import unittest

import pandas as pd
from pandas.testing import assert_frame_equal

from problems.problem_596 import find_classes


class TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.courses = {
            "student": ["A", "B", "C", "D", "E", "F", "G", "H", "I"],
            "class": [
                "Math",
                "English",
                "Math",
                "Biology",
                "Math",
                "Computer",
                "Math",
                "Math",
                "Math",
            ],
        }
        self.expected = {
            "class": ["Math"],
        }

    def test_find_classes(self) -> None:
        actual = find_classes(pd.DataFrame(self.courses))
        expected = pd.DataFrame(self.expected)
        assert_frame_equal(actual, expected)
