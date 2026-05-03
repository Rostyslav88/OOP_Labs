class ISystemLogger:
    def write_log(self, message): pass

class TxtFileLogger(ISystemLogger):
    def write_log(self, message):
        print(f"[ФАЙЛ] Запис: {message}")

class RemoteServerLogger(ISystemLogger):
    def write_log(self, message):
        print(f"[СЕРВЕР] Відправлено: {message}")

class TerminalConsoleLogger(ISystemLogger):
    def write_log(self, message):
        print(f"[КОНСОЛЬ] {message}")

class SystemHealthMonitor:
    def __init__(self, logger: ISystemLogger):
        self.logger = logger
        
    def perform_system_check(self):
        self.logger.write_log("Перевірка стану мережі: Успішно")

file_monitor = SystemHealthMonitor(TxtFileLogger())
file_monitor.perform_system_check()

server_monitor = SystemHealthMonitor(RemoteServerLogger())
server_monitor.perform_system_check()

console_monitor = SystemHealthMonitor(TerminalConsoleLogger())
console_monitor.perform_system_check()