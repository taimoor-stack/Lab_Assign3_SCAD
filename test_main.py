import unittest
from main import add_numbers, multiply_numbers, subtract_numbers, divide_numbers

class TestCalculatorFunctions(unittest.TestCase):
    
    def test_add_numbers(self):
        """Test addition function"""
        self.assertEqual(add_numbers(5, 3), 11)
        self.assertEqual(add_numbers(-1, 1), 0)
        self.assertEqual(add_numbers(0, 0), 0)
        self.assertEqual(add_numbers(-5, -3), -8)
    
    def test_multiply_numbers(self):
        """Test multiplication function"""
        self.assertEqual(multiply_numbers(5, 3), 15)
        self.assertEqual(multiply_numbers(-2, 4), -8)
        self.assertEqual(multiply_numbers(0, 10), 0)
        self.assertEqual(multiply_numbers(-3, -3), 9)
    
    def test_subtract_numbers(self):
        """Test subtraction function"""
        self.assertEqual(subtract_numbers(5, 3), 2)
        self.assertEqual(subtract_numbers(10, 7), 3)
        self.assertEqual(subtract_numbers(0, 5), -5)
        self.assertEqual(subtract_numbers(100, 50), 50)
    
    def test_divide_numbers(self):
        """Test division function"""
        self.assertEqual(divide_numbers(10, 2), 5)
        self.assertEqual(divide_numbers(7, 2), 3.5)
        self.assertEqual(divide_numbers(100, 4), 25)
        
        # Test division by zero raises error
        with self.assertRaises(ValueError):
            divide_numbers(5, 0)
        with self.assertRaises(ValueError):
            divide_numbers(10, 0)

if __name__ == "__main__":
    unittest.main()
