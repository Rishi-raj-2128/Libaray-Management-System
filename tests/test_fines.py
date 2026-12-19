import unittest

from return_books import calculate_fine


class FineCalculationTests(unittest.TestCase):
    def test_no_late_days(self):
        self.assertEqual(calculate_fine(0), 0)

    def test_first_week(self):
        self.assertEqual(calculate_fine(7), 70)

    def test_second_week_progression(self):
        self.assertEqual(calculate_fine(14), 210)

    def test_third_week_progression(self):
        self.assertEqual(calculate_fine(21), 630)


if __name__ == "__main__":
    unittest.main()
