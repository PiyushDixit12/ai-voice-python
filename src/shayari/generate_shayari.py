from TTS.api import TTS
import os

# Load XTTS v2
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

# Shayari with emotional pauses
text = """
हम खामोश… ज़रूर हैं,  
कमज़ोर… नहीं।  

बस बोलना छोड़ दिया है…  
बेकार लोगों के लिए।
"""

# Paths
voice_file = "E:/ai-voice/recordings/piyush_own_voice.wav"
output_file = "E:/ai-voice/output/shayari_hi_01.wav"

# Generate
tts.tts_to_file(
    text=text.strip(),
    speaker_wav=voice_file,
    language="hi",
    file_path=output_file
)

print("Generated:", output_file)

