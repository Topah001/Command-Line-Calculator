import unittest

from calculator import calculate


class CalculateTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate("+", 2, 3), 5)

    def test_subtraction(self):
        self.assertEqual(calculate("-", 2, 3), -1)

    def test_multiplication(self):
        self.assertEqual(calculate("*", 2, 3), 6)

    def test_division(self):
        self.assertEqual(calculate("/", 6, 3), 2)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("/", 1, 0)

    def test_unsupported_operator(self):
        with self.assertRaises(ValueError):
            calculate("%", 1, 2)


if __name__ == "__main__":
    unittest.main()
