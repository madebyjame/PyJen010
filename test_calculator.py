import unittest
from calculator import add


class TestCalculator(unittest.TestCase):
    def test_add_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative(self):
        self.assertEqual(add(-1, -4), -5)

    def test_add_zero(self):
        self.assertEqual(add(0, 7), 7)

    def test_add_float(self):
        self.assertAlmostEqual(add(1.5, 2.25), 3.75)

    def test_add_large(self):
        self.assertEqual(add(1000000, 2500000), 3500000)


if __name__ == "__main__":
    unittest.main()
