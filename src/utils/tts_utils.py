from TTS.api import TTS
import uuid
import os

VOICE_FILE = "E:/ai-voice/recordings/piyush_own_voice.wav"
OUTPUT_DIR = "E:/api-voice/output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load once (singleton)
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")


def generate_audio_file(text: str) -> str:
    file_id = str(uuid.uuid4())
    output_path = os.path.join(OUTPUT_DIR, f"{file_id}.wav")

    tts.tts_to_file(
        text=text.strip(),
        speaker_wav=VOICE_FILE,
        language="hi",
        file_path=output_path
    )

    return output_path
