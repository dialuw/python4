# Task 13: Unit Testing

import unittest

def square(n):
    return n ** 2

def cube(n):
    return n ** 3

def add(a, b):
    return a + b

class TestMathFunctions(unittest.TestCase):
    """Test cases for square, cube, and add functions"""

    def test_square(self):
        """Test the square function"""
        self.assertEqual(square(4), 16)
        self.assertEqual(square(0), 0)
        self.assertEqual(square(-3), 9)
        self.assertEqual(square(2.5), 6.25)

    def test_cube(self):
        """Test the cube function"""
        self.assertEqual(cube(3), 27)
        self.assertEqual(cube(0), 0)
        self.assertEqual(cube(-2), -8)
        self.assertEqual(cube(2.0), 8.0)

    def test_add(self):
        """Test the add function"""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(-5, -3), -8)
        self.assertEqual(add(2.5, 3.5), 6.0)

class TestEdgeCases(unittest.TestCase):
    """Additional test cases for edge scenarios"""

    def test_square_large_numbers(self):
        self.assertEqual(square(1000), 1000000)
        self.assertEqual(square(-1000), 1000000)

    def test_cube_negative_numbers(self):
        self.assertEqual(cube(-5), -125)
        self.assertEqual(cube(-10), -1000)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-10, 5), -5)
        self.assertEqual(add(-7, -8), -15)

if __name__ == "__main__":
    print("Running Unit Tests...")
    print("=" * 40)
    unittest.main()