from fastapi import FastAPI
from pydantic import BaseModel
import os
from tts_engine import generate_voice
from audio_utils import convert_to_mp3

app = FastAPI()

VOICE_FILE = os.path.join("recordings", "myvoice.wav")
OUTPUT_FOLDER = "output"

class TTSRequest(BaseModel):
    text: str
    language: str = "hi"
    format: str = "wav"  # wav or mp3

@app.post("/generate-voice")
def generate(request: TTSRequest):
    output_file = os.path.join(OUTPUT_FOLDER, "output.wav")
    generate_voice(request.text, VOICE_FILE, output_file, request.language)

    if request.format.lower() == "mp3":
        mp3_file = os.path.join(OUTPUT_FOLDER, "output.mp3")
        convert_to_mp3(output_file, mp3_file)
        return {"file": mp3_file}

    return {"file": output_file}
