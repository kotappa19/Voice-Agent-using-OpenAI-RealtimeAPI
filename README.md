# Voice Agent

## Overview

Voice Agent is a lightweight Python client that demonstrates how to stream microphone audio to OpenAI's Realtime API and receive low-latency, spoken responses. The agent establishes a persistent WebSocket session, captures live audio from the default input device, sends it to the model, and plays the generated audio back through the system speakers.

## Features

- Real-time bidirectional audio streaming with the OpenAI Realtime API.
- Automatic session bootstrap with configurable system instructions and voice selection.
- Microphone capture and buffering with back-pressure handling to avoid audio drops.
- Output audio decoding and playback on a dedicated worker thread.
- Simple configuration management via environment variables and optional `.env` file.

## Architecture

| Component | Path | Responsibility |
| --- | --- | --- |
| `main.py` | `main.py` | Entry point; wires up the WebSocket client and runs the event loop. |
| `config.py` | `voice_agent/config.py` | Loads environment variables, API keys, and audio constants. |
| `websocket_handlers.py` | `voice_agent/websocket_handlers.py` | Handles session setup, incoming events, and dispatches audio to encoder/decoder. |
| `audio/microphone.py` | `voice_agent/audio/microphone.py` | Streams microphone input, converts it to base64 PCM, and pushes it upstream. |
| `audio/encoding.py` | `voice_agent/audio/encoding.py` | Converts between float samples, PCM bytes, and base64 payloads. |
| `audio/playback.py` | `voice_agent/audio/playback.py` | Manages a playback queue and writes decoded audio to the output device. |

## Getting Started

### Prerequisites

- macOS or Linux with Python 3.10+
- [PortAudio](http://www.portaudio.com/) (installed automatically with `sounddevice` on most platforms)
- An OpenAI API key enabled for the Realtime API beta

### Installation

```bash
# 1. Clone the repository
 git clone https://github.com/your-username/voice-agent.git
 cd voice-agent

# 2. Create and activate a virtual environment (recommended)
 python -m venv .venv
 source .venv/bin/activate  # On Windows use: .venv\\Scripts\\activate

# 3. Install dependencies
 pip install -r requirements.txt
```

> If you are distributing this project, include `requirements.txt` with at least `websocket-client`, `sounddevice`, `numpy`, and `python-dotenv`.

### Configuration

1. Copy `.env.example` to `.env` (or create a new `.env` file in the project root).
2. Set your secrets and runtime configuration:

```
OPENAI_API_KEY=sk-...
```

`voice_agent/config.py` will automatically read the `.env` file (using `python-dotenv` if present) and populate environment variables before the rest of the modules import them.

### Running the agent

```bash
python main.py
```

- Speak into your microphone when prompted.
- The assistant streams responses back and plays them through your default speaker.
- Transcriptions and status messages appear in the console for quick debugging.

> When exposing the agent beyond your machine, tunnel only the API-facing endpoint (e.g., via ngrok) rather than the local WebSocket server.

## Customisation

- Modify `SESSION_UPDATE_EVENT` in `voice_agent/websocket_handlers.py` to adjust the assistant instructions, voice, or turn detection behaviour.
- Change audio capture/playback parameters such as `SAMPLE_RATE`, `CHANNELS`, or `CHUNK_SIZE` in `voice_agent/config.py` to match your hardware.
- For advanced workflows, hook into `on_message` to branch on additional event types (e.g., transcripts, tool calls).

## Project Structure

```
voice-agent/
├── main.py
├── README.md
├── voice_agent/
│   ├── __init__.py
│   ├── audio/
│   │   ├── __init__.py
│   │   ├── encoding.py
│   │   ├── microphone.py
│   │   └── playback.py
│   ├── config.py
│   └── websocket_handlers.py
└── voice-agent/  # Optional local virtual environment
```

## Troubleshooting

- **No audio input/output**: Ensure your system audio devices are accessible and not claimed by other applications. On macOS, grant microphone access to your terminal.
- **`OPENAI_API_KEY` not set**: Confirm the variable is in your shell environment or `.env` file before running `main.py`.
- **Playback glitches**: Tuning `CHUNK_SIZE` in `voice_agent/config.py` can help on slower machines.
- **SSL or connection errors**: Check network connectivity and verify that your OpenAI account is enrolled in the Realtime API beta.

## Extending the Agent

- Add local wake-word detection before streaming to reduce unnecessary API usage.
- Record conversation transcripts for analytics or debugging.
- Integrate callback hooks for tool invocation or custom business logic.

## License

Specify a license for your project (e.g., MIT, Apache 2.0) so others know how they may use it.
