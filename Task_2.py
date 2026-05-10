import unittest

class LibraryItem:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def details(self):
        return f"'{self.title}' by {self.author}, {self.year}"

class TestLibraryItem(unittest.TestCase):
    def test_details(self):
        item = LibraryItem("Кобзар", "Тарас Шевченко", 1840)
        expected_string = "'Кобзар' by Тарас Шевченко, 1840"
        self.assertEqual(item.details(), expected_string)

if __name__ == '__main__':
    book = LibraryItem("Кобзар", "Тарас Шевченко", 1840)
    print("Демонстрація роботи LibraryItem:")
    print(book.details())
    print("\nЗапуск модульних тестів:")
    unittest.main(exit=False)