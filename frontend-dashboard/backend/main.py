import json
import asyncio
from fastapi import FastAPI, WebSocket
from kafka import KafkaConsumer

app = FastAPI()

def json_deserializer(data):
    return json.loads(data.decode("utf-8"))

consumer = KafkaConsumer(
    'sentiment-results',
    bootstrap_servers=['redpanda:29092'],
    value_deserializer=json_deserializer,
    auto_offset_reset='latest' # Start from the newest message
)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("Frontend client connected.")
    try:
        # Continuously listen for messages from Redpanda
        for message in consumer:
            # Send the message to the frontend client
            await websocket.send_json(message.value)
    except Exception as e:
        print(f"Error: {e}")
    finally:
        print("Frontend client disconnected.")