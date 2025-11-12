import json
import queue
import threading

import sounddevice as sd
from websocket import WebSocketConnectionClosedException

from voice_agent.audio.encoding import base64_encode_audio
from voice_agent.config import CHANNELS, CHUNK_SIZE, SAMPLE_RATE

mic_queue = queue.Queue(maxsize=10)


def _microphone_callback(indata, frames, time_info, status):
    if status:
        print(f"InputStream status: {status}")
    try:
        mic_queue.put_nowait(indata.copy())
    except queue.Full:
        print("Microphone queue is full; dropping chunk.")


def _stream_microphone_audio(ws):
    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32",
        callback=_microphone_callback,
        blocksize=CHUNK_SIZE,
    ):
        print("Microphone stream started. Speak into the mic...")
        while True:
            chunk = mic_queue.get()
            channel_data = chunk[:, 0] if getattr(chunk, "ndim", 1) > 1 else chunk
            base64_chunk = base64_encode_audio(channel_data)
            event = {"type": "input_audio_buffer.append", "audio": base64_chunk}
            try:
                ws.send(json.dumps(event))
            except WebSocketConnectionClosedException:
                print("WebSocket connection closed; stopping microphone stream.")
                break


def start_microphone_stream(ws):
    thread = threading.Thread(target=_stream_microphone_audio, args=(ws,), daemon=True)
    thread.start()
    return thread


