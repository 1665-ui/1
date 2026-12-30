import unittest

from addition import add


class AdditionTests(unittest.TestCase):
    def test_two_positive_integers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_zero(self):
        self.assertEqual(add(7, 0), 7)

    def test_negative_and_positive(self):
        self.assertEqual(add(-8, 3), -5)
