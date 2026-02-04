from TTS.api import TTS
import os

tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

voice_file = "E:/ai-voice/recordings/piyush_own_voice.wav"
output_dir = "E:/ai-voice/output/"
os.makedirs(output_dir, exist_ok=True)

shayari_list = [
    "Hum khamosh... zaroor hain, kamzor... nahi.",
    "Sheeshe jaise log the... toot kar bhi awaaz nahi ki."
    ]

for i, text in enumerate(shayari_list):
    out_path = f"{output_dir}shayari_{i+1}.wav"
    tts.tts_to_file(
        text=text,
        speaker_wav=voice_file,
        language="hi",
        file_path=out_path
    )
    print("Generated:", out_path)
