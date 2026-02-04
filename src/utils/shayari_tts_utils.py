from io import BytesIO
from pydub import AudioSegment
from TTS.api import TTS
import numpy as np

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

def silence(sec):
    return AudioSegment.silent(duration=int(sec * 1000))

def generate_shayari_audio_bytes(text, pause_config):
    lines = text.split("\n")
    final_audio = AudioSegment.empty()

    for line in lines:
        parts = line.split("…")

        for part in parts:
            if part.strip() == "":
                continue

            wav_list = tts.tts(
                text=part,
                speaker_wav="E:/ai-voice/recordings/piyush_own_voice.wav",
                language="hi"
            )

            # list -> numpy
            wav_np = np.array(wav_list)

            # 🔥 FLOAT -> INT16 (MOST IMPORTANT LINE)
            wav_int16 = (wav_np * 32767).astype(np.int16)

            segment = AudioSegment(
                wav_int16.tobytes(),
                frame_rate=22050,
                sample_width=2,   # 16-bit
                channels=1
            )

            final_audio += segment
            final_audio += silence(pause_config["ellipsis_pause"])

        final_audio += silence(pause_config["line_pause"])

    buffer = BytesIO()
    final_audio.export(buffer, format="wav")
    buffer.seek(0)
    return buffer
