import unittest

class MathTool:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Division by zero")
        return a / b

class TestMathTool(unittest.TestCase):
    def setUp(self):
        self.math = MathTool()

    def test_add(self):
        self.assertEqual(self.math.add(5, 3), 8)

    def test_subtract(self):
        self.assertEqual(self.math.subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(self.math.multiply(3, 7), 21)

    def test_divide(self):
        self.assertEqual(self.math.divide(15, 3), 5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.math.divide(10, 0)

if __name__ == '__main__':
    tool = MathTool()
    print("Демонстрація роботи MathTool:")
    print("5 + 3 =", tool.add(5, 3))
    print("10 - 4 =", tool.subtract(10, 4))
    print("3 * 7 =", tool.multiply(3, 7))
    print("15 / 3 =", tool.divide(15, 3))
    print("\nЗапуск модульних тестів:")
    unittest.main(exit=False)