class IVoiceCaller:
    def make_voice_call(self): pass

class IMessageSender:
    def send_text_message(self): pass

class INetworkConnector:
    def connect_to_internet(self): pass

class IDataTransmitter:
    def transmit_sensor_data(self): pass

class ModernSmartphone(IVoiceCaller, IMessageSender, INetworkConnector):
    def make_voice_call(self):
        print("Дзвінок зі смартфона")
        
    def send_text_message(self):
        print("SMS зі смартфона")
        
    def connect_to_internet(self):
        print("Смартфон у мережі")

class SmartTemperatureSensor(IDataTransmitter, INetworkConnector):
    def connect_to_internet(self):
        print("Сенсор підключено до мережі")
        
    def transmit_sensor_data(self):
        print("Передача показників температури")

phone = ModernSmartphone()
phone.connect_to_internet()
phone.make_voice_call()
phone.send_text_message()

sensor = SmartTemperatureSensor()
sensor.connect_to_internet()
sensor.transmit_sensor_data()