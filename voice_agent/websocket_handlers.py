import json

from voice_agent.audio.encoding import decode_output_audio
from voice_agent.audio.microphone import start_microphone_stream
from voice_agent.audio.playback import enqueue_audio_chunk, ensure_playback_thread

SESSION_UPDATE_EVENT = {
    "type": "session.update",
    "session": {
        "type": "realtime",
        "instructions": "You are a helpful assistant. always respond in the english language.",
        "audio": {
            "input": {
                "turn_detection": {
                    "type": "semantic_vad",
                    "eagerness": "auto",
                    "create_response": True,
                    "interrupt_response": False,
                }
            },
            "output": {
                "voice": "marin"
            }
        },
    },
}


def on_open(ws):
    print("Connected to server.")
    ws.send(json.dumps(SESSION_UPDATE_EVENT))
    ensure_playback_thread()
    start_microphone_stream(ws)


def on_message(ws, message):
    data = json.loads(message)
    event_name = data.get("type")

    if event_name == "response.output_audio_transcript.done":
        print("Response audio transcription completed: ", data.get("transcript"))

    if event_name == "response.output_audio.delta":
        audio_chunk = decode_output_audio(data.get("delta"))
        if audio_chunk is not None:
            enqueue_audio_chunk(audio_chunk)

    if event_name == "response.output_audio.done":
        print("Audio response complete.")

    if event_name == "conversation.item.input_audio_transcription.completed":
        print("Input audio transcription completed: ", data.get("transcript"))


