import base64
import binascii
import struct

import numpy as np

from voice_agent.config import CHANNELS


def float_to_16bit_pcm(float32_array):
    clipped = np.clip(float32_array, -1.0, 1.0)
    return b"".join(struct.pack("<h", int(sample * 32767)) for sample in clipped)


def base64_encode_audio(float32_array):
    pcm_bytes = float_to_16bit_pcm(float32_array)
    return base64.b64encode(pcm_bytes).decode("ascii")


def decode_output_audio(base64_chunk):
    if not base64_chunk:
        return None
    try:
        audio_bytes = base64.b64decode(base64_chunk)
    except (binascii.Error, ValueError) as exc:
        print(f"Failed to decode output audio chunk: {exc}")
        return None

    if not audio_bytes:
        return None

    pcm16 = np.frombuffer(audio_bytes, dtype=np.int16)
    if pcm16.size == 0:
        return None
    if pcm16.size % CHANNELS != 0:
        print("Unexpected audio frame size; dropping chunk.")
        return None

    float_samples = pcm16.astype(np.float32) / 32768.0
    return float_samples.reshape(-1, CHANNELS)


