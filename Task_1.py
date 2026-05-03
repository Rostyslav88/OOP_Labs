class ReportFormatter:
    def generate_report(self, data):
        return f"Звіт по дзвінках: {data}"

class ReportStorage:
    def save_to_file(self, content, filename):
        print(f"Збережено текст '{content}' у файл {filename}")

class SubscriberProfile:
    def __init__(self, phone_number):
        self.phone_number = phone_number
        
    def get_details(self):
        return self.phone_number

class SmsService:
    def send_message(self, number, message):
        print(f"Відправлено SMS на номер {number}: {message}")

class BillingCalculator:
    def calculate_balance(self, number):
        print(f"Баланс для номера {number} становить 150 грн")

formatter = ReportFormatter()
report_content = formatter.generate_report("10 хв, 5 SMS")
storage = ReportStorage()
storage.save_to_file(report_content, "report.txt")

subscriber = SubscriberProfile("+380501234567")
phone = subscriber.get_details()

sms = SmsService()
sms.send_message(phone, "Ваш тариф успішно змінено")

billing = BillingCalculator()
billing.calculate_balance(phone)