import unittest

from main import passing_score, select_participants


class TestTask1(unittest.TestCase):
  
    def test_passing_score_with_repeats(self):
        values = [5, 9, 7, 9, 7]
        self.assertEqual(passing_score(values, 3), 7)
        self.assertEqual(values, [5, 9, 7, 9, 7])

    def test_select_not_below_passing(self):
        self.assertEqual(select_participants([5, 9, 7, 9, 7], 7), [1, 2, 3, 4])


if __name__ == "__main__":
    unittest.main()