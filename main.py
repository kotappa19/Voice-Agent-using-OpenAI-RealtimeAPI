# example requires websocket-client library:
# pip install websocket-client

import websocket

from voice_agent.config import HEADERS, REALTIME_URL
from voice_agent.websocket_handlers import on_message, on_open


def create_realtime_app():
    if not HEADERS:
        raise RuntimeError("OPENAI_API_KEY is not set in the environment.")
    return websocket.WebSocketApp(
        REALTIME_URL,
        header=HEADERS,
        on_open=on_open,
        on_message=on_message,
    )


def main():
    ws = create_realtime_app()
    ws.run_forever()


if __name__ == "__main__":
    main()