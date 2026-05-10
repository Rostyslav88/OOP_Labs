import asyncio
import websockets
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

class AsyncWebSocketClient:
    def __init__(self):
        self._connection = None
        self._is_connected = False

    async def connect(self, url: str):
        try:
            self._connection = await websockets.connect(url)
            self._is_connected = True
            logging.info(f"Успішно встановлено з'єднання з {url}")
        except websockets.exceptions.WebSocketException as ws_err:
            logging.error(f"Помилка протоколу WebSocket під час підключення: {ws_err}")
        except Exception as e:
            logging.error(f"Непередбачена помилка підключення: {e}")

    async def send_message(self, message: str):
        if not self._is_connected or self._connection is None:
            logging.warning("Неможливо відправити повідомлення: немає активного з'єднання.")
            return
        
        try:
            await self._connection.send(message)
            logging.info(f"Відправлено: '{message}'")
        except Exception as e:
            logging.error(f"Помилка під час відправки даних: {e}")

    async def receive_message(self):
        if not self._is_connected or self._connection is None:
            logging.warning("Неможливо отримати повідомлення: немає активного з'єднання.")
            return None
        
        try:
            response = await self._connection.recv()
            logging.info(f"Отримано відповідь: '{response}'")
            return response
        except websockets.exceptions.ConnectionClosed:
            logging.warning("З'єднання було неочікувано закрито сервером.")
            self._is_connected = False
        except Exception as e:
            logging.error(f"Помилка під час отримання даних: {e}")
            return None

    async def close_connection(self):
        if self._connection and self._is_connected:
            try:
                await self._connection.close()
                self._is_connected = False
                logging.info("З'єднання успішно закрито.")
            except Exception as e:
                logging.error(f"Помилка під час закриття з'єднання: {e}")
        else:
            logging.info("З'єднання вже закрите або не було встановлене.")

async def main():
    target_url = "wss://ws.postman-echo.com/raw"
    
    ws_client = AsyncWebSocketClient()

    await ws_client.connect(target_url)
    
    await ws_client.send_message("Вітаю, сервере! Це перевірка WebSocket-з'єднання.")
    
    await ws_client.receive_message()
    
    await ws_client.close_connection()

if __name__ == "__main__":
    asyncio.run(main())