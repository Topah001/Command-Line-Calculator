import unittest
from unittest.mock import patch

from calculator import calculate, main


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


class MainTests(unittest.TestCase):
    def test_large_results_are_not_shortened(self):
        with patch("builtins.input", side_effect=["1234567", "+", "1", "q"]), patch("builtins.print") as output:
            main()
        output.assert_any_call("Result: 1234568")


if __name__ == "__main__":
    unittest.main()
