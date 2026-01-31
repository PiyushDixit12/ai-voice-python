from TTS.api import TTS
import os

# Load the model only once
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

def generate_voice(text: str, speaker_file: str, output_file: str, language="hi"):
    """
    Generate voice from text using your personal voice
    """
    tts.tts_to_file(
        text=text,
        speaker_wav=speaker_file,
        language=language,
        file_path=output_file
    )
    return output_file
