import os

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

SEGMENT_LENGTH = float(os.getenv("SEGMENT_LENGTH", 2.0))
VOLUME_SCALE = float(os.getenv("VOLUME_SCALE", 2.0))
