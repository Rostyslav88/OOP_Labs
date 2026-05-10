import unittest
from unittest.mock import Mock

class NotificationService:
    def send(self, message, user):
        print(f"Відправлено повідомлення: '{message}' користувачу: {user}")

class UserManager:
    def __init__(self, notification_service):
        self.notification_service = notification_service

    def notify_user(self, user, message):
        self.notification_service.send(message, user)

class TestUserManager(unittest.TestCase):
    def test_notify_user(self):
        mock_service = Mock(spec=NotificationService)
        manager = UserManager(mock_service)
        
        manager.notify_user("Ivan", "Hello, Ivan!")
        
        mock_service.send.assert_called_once_with("Hello, Ivan!", "Ivan")

if __name__ == '__main__':
    real_service = NotificationService()
    manager = UserManager(real_service)
    print("Демонстрація роботи UserManager з реальним сервісом:")
    manager.notify_user("Ivan", "Hello, Ivan!")
    print("\nЗапуск модульних тестів (перевірка роботи mock-об'єкта):")
    unittest.main(exit=False)