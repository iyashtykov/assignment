import unittest
from . import big_numbers


class BigNumbersTest(unittest.TestCase):
    def test_add_tariff(self):
        self.assertEqual(big_numbers.add_tariff(200, 25), 250, "The tariff is WRONG!")

    def test_wall_height(self):
        self.assertEqual(big_numbers.wall_height(10, 3), 30, "Bad wall. Very bad wall!")

    def test_golf_score(self):
        self.assertEqual(big_numbers.golf_score(80, 12), 68, "The scorecard is RIGGED!")

    def test_ten_feet_higher(self):
        self.assertEqual(big_numbers.ten_feet_higher(30), 40, "The wall must get 10 feet higher!")


if __name__ == '__main__':
    unittest.main()
