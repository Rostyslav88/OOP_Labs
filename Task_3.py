class BaseNetworkConnection:
    def establish_link(self):
        pass

class LteNetworkConnection(BaseNetworkConnection):
    def establish_link(self):
        print("Встановлено підключення LTE")

class WifiNetworkConnection(BaseNetworkConnection):
    def establish_link(self):
        print("Встановлено підключення Wi-Fi")

class SatelliteLink:
    def sync_and_connect(self):
        print("Синхронізація із супутником виконана")

def start_standard_connection(connection: BaseNetworkConnection):
    connection.establish_link()

start_standard_connection(LteNetworkConnection())
start_standard_connection(WifiNetworkConnection())

satellite = SatelliteLink()
satellite.sync_and_connect()