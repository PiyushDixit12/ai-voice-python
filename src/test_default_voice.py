# # src/test_default_voice.py
# from TTS.api import TTS
# import os
# import torch

# from TTS.tts.configs.xtts_config import XttsConfig
# from TTS.tts.models.xtts import XttsAudioConfig, XttsArgs
# from TTS.config.shared_configs import BaseDatasetConfig

# # Allow XTTS checkpoint to load safely in PyTorch 2.6+
# torch.serialization.add_safe_globals([
#     XttsConfig,
#     XttsAudioConfig,
#     XttsArgs,
#     BaseDatasetConfig
# ])

# # Load the XTTS model
# tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

# # Text to convert
# text = "मैं आपकी ही आवाज़ में बोल रहा हूँ"

# # Output file
# output_file = os.path.join("..", "output", "test_default.wav")
# voice_file = "E:/ai-voice/recordings/Hindi_F_Sujata.wav"   # ABSOLUTE PATH

# # Generate audio using a random speaker and specify language
# tts.tts_to_file(
#     text=text,
#     speaker_wav=voice_file,    # or use speaker_wav="myvoice.wav" for your own voice
#     language="hi",       # "hi" for Hindi, "en" for English
#     file_path=output_file
# )

# print(f"Test voice generated: {output_file}")

# src/test_default_voice.py
from TTS.api import TTS
import os

tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

text = "मैं आपकी ही आवाज़ में बोल रहा हूँ"

# voice_file = "E:/ai-voice/recordings/Hindi_F_Sujata.wav"
voice_file = "E:/ai-voice/recordings/piyush_own_voice.wav"
output_file = "E:/ai-voice/output/piyush-output.wav"

tts.tts_to_file(
    text=text,
    speaker_wav=voice_file,
    language="hi",
    file_path=output_file
)

print("Done! Generated:", output_file)
