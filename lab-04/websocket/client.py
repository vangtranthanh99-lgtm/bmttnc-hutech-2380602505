import asyncio
import tornado.websocket


class WebSocketClient:
    def __init__(self):
        self.connection = None

    async def run(self):
        while True:
            try:
                print("Reading...")
                self.connection = await tornado.websocket.websocket_connect(
                    url="ws://localhost:8888/websocket/",
                    ping_interval=10,
                    ping_timeout=10,
                )
            except Exception:
                print("Could not reconnect, retrying in 3 seconds...")
                await asyncio.sleep(3)
                continue

            while True:
                message = await self.connection.read_message()
                if message is None:
                    print("Disconnected, reconnecting...")
                    break
                print(f"Received word from server: {message}")


async def main():
    client = WebSocketClient()
    await client.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Client stopped")