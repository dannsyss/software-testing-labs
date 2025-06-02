import unittest
from nose2.tools import params
from functions import add, divide, is_even, multiply, subtract


class TestMathFunctions(unittest.TestCase):

    @params((2, 3, 5), (0, 0, 0), (-1, 1, 0), (10, -5, 5), (1.5, 2.5, 4.0))
    def test_add(self, a, b, expected):
        self.assertEqual(add(a, b), expected)

    @params((5, 3, 2), (0, 0, 0), (-1, -1, 0), (10, 15, -5), (3.5, 1.5, 2.0))
    def test_subtract(self, a, b, expected):
        self.assertEqual(subtract(a, b), expected)

    @params((2, 3, 6), (0, 5, 0), (-2, -3, 6), (10, 0.5, 5), (1.5, 2, 3.0))
    def test_multiply(self, a, b, expected):
        self.assertEqual(multiply(a, b), expected)

    @params((6, 3, 2), (10, 2, 5), (-9, 3, -3), (5, 2, 2.5), (1, 4, 0.25))
    def test_divide(self, a, b, expected):
        self.assertEqual(divide(a, b), expected)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    @params((2, True), (3, False), (0, True), (-4, True), (-7, False))
    def test_is_even(self, num, expected):
        self.assertEqual(is_even(num), expected)


if __name__ == '__main__':
    unittest.main()
