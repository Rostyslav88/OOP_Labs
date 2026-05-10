import asyncio
import json
import requests
import websockets
import ssl
import paho.mqtt.client as mqtt

class MQTTClient:
    def __init__(self, broker, port, username, password):
        self.broker = broker
        self.port = port
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.client.username_pw_set(username, password)
        self.client.tls_set(tls_version=ssl.PROTOCOL_TLS)

    def connect(self):
        self.client.connect(self.broker, self.port)
        self.client.loop_start()

    def publish(self, topic, message):
        msg_info = self.client.publish(topic, message, qos=1)
        msg_info.wait_for_publish()

    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()

class DataPipeline:
    def __init__(self, rest_url, ws_url):
        self.rest_url = rest_url
        self.ws_url = ws_url

    def fetch_from_rest(self):
        response = requests.get(self.rest_url)
        response.raise_for_status()
        return response.json()

    async def process_via_websocket(self, data):
        async with websockets.connect(self.ws_url) as ws:
            await ws.send(json.dumps(data))
            return await ws.recv()

async def main():
    pipeline = DataPipeline(
        "https://jsonplaceholder.typicode.com/todos/10",
        "wss://ws.postman-echo.com/raw"
    )

    rest_data = pipeline.fetch_from_rest()
    ws_data = await pipeline.process_via_websocket(rest_data)

    broker_url = "8024479b0cda402485f48d0ad4a02067.s1.eu.hivemq.cloud"
    broker_port = 8883
    broker_user = "dubas"
    broker_pass = "dubas1QQ"

    mqtt_client = MQTTClient(broker_url, broker_port, broker_user, broker_pass)
    mqtt_client.connect()
    mqtt_client.publish("university/telecom/lab8/data", ws_data)
    mqtt_client.disconnect()
    
    print("Дані успішно пройшли повний цикл передачі.")
    print(ws_data)

if __name__ == "__main__":
    asyncio.run(main())