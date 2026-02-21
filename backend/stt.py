import whisper
import os

# Load a smaller model for faster processing ("tiny" is much faster than "base")
model = whisper.load_model("tiny")

def transcribe(audio_path: str) -> str:
    """
    Transcribes an audio file using OpenAI Whisper.
    """
    if not os.path.exists(audio_path):
        return ""

    try:
        result = model.transcribe(audio_path)
        return result.get("text", "").strip()
    except Exception as e:
        print(f"Whisper error: {e}")
        return ""
