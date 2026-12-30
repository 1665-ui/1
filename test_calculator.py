import unittest

import calculator


class CalculatorTests(unittest.TestCase):
    def test_add_positive_integers(self):
        self.assertEqual(calculator.add(2, 3), 5)

    def test_add_negative_integers(self):
        self.assertEqual(calculator.add(-4, -5), -9)

    def test_subtract_negative_result(self):
        self.assertEqual(calculator.subtract(3, 8), -5)

    def test_subtract_negative_operand(self):
        self.assertEqual(calculator.subtract(7, -2), 9)

    def test_multiply_mixed_signs(self):
        self.assertEqual(calculator.multiply(-3, 7), -21)

    def test_multiply_zero(self):
        self.assertEqual(calculator.multiply(12, 0), 0)

    def test_divide_fractional_result(self):
        self.assertEqual(calculator.divide(7, 2), 3.5)

    def test_divide_negative_result(self):
        self.assertEqual(calculator.divide(6, -3), -2.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(5, 0)

    def test_divide_by_positive_half(self):
        self.assertEqual(calculator.divide(7, 0.5), 14.0)

    def test_divide_by_negative_fraction(self):
        self.assertEqual(calculator.divide(9, -1.5), -6.0)
