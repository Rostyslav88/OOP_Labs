import unittest
from parameterized import parameterized

def check_even(number):
    return number % 2 == 0

class TestCheckEven(unittest.TestCase):
    @parameterized.expand([
        ("positive_even", 4, True),
        ("positive_odd", 7, False),
        ("negative_even", -8, True),
        ("negative_odd", -3, False),
        ("zero", 0, True)
    ])
    def test_check_even(self, name, val, expected):
        self.assertEqual(check_even(val), expected)

if __name__ == '__main__':
    print("Демонстрація роботи функції check_even:")
    print("Число 4 парне?", check_even(4))
    print("Число 7 парне?", check_even(7))
    print("Число 0 парне?", check_even(0))
    print("\nЗапуск параметризованих тестів:")
    unittest.main(exit=False)