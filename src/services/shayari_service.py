from src.utils.shayari_tts_utils import generate_shayari_audio_bytes

def generate_shayari_voice(req):
    return generate_shayari_audio_bytes(
        text=req.text,
        pause_config=req.pause_config
    )
