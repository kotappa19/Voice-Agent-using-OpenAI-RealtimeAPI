import queue
import threading

import sounddevice as sd

from voice_agent.config import CHANNELS, CHUNK_SIZE, SAMPLE_RATE

playback_queue = queue.Queue(maxsize=50)
_playback_thread_started = threading.Event()


def _stream_speaker_audio():
    with sd.OutputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32",
        blocksize=CHUNK_SIZE,
    ) as stream:
        print("Speaker stream started. Playing assistant audio...")
        while True:
            chunk = playback_queue.get()
            if chunk is None:
                _playback_thread_started.clear()
                break
            if getattr(chunk, "size", 0) == 0:
                continue
            try:
                stream.write(chunk)
            except Exception as exc:  # sounddevice errors
                print(f"Speaker stream error: {exc}")
                _playback_thread_started.clear()
                break


def ensure_playback_thread():
    if _playback_thread_started.is_set():
        return
    threading.Thread(target=_stream_speaker_audio, daemon=True).start()
    _playback_thread_started.set()


def enqueue_audio_chunk(chunk):
    if chunk is None:
        return
    try:
        playback_queue.put_nowait(chunk)
    except queue.Full:
        print("Playback queue is full; dropping chunk.")


