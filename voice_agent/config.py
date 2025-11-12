import os
from pathlib import Path

def _manual_env_load(env_path):
    with env_path.open("r", encoding="utf-8") as env_file:
        for line in env_file:
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if "=" not in stripped:
                continue
            key, value = stripped.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def _load_environment():
    project_root = Path(__file__).resolve().parent.parent
    env_path = project_root / ".env"
    if env_path.exists():
        try:
            from dotenv import load_dotenv
        except ImportError:
            load_dotenv = None

        if load_dotenv:
            load_dotenv(dotenv_path=env_path)
        else:
            _manual_env_load(env_path)


_load_environment()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

REALTIME_URL = "wss://api.openai.com/v1/realtime?model=gpt-realtime"
HEADERS = ["Authorization: Bearer " + OPENAI_API_KEY] if OPENAI_API_KEY else []

SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK_SIZE = 1024


