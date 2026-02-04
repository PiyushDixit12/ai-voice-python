from src.utils.tts_utils import generate_audio_file
import zipfile
import uuid
import os

OUTPUT_DIR = "E:/api-voice/output"


def generate_single(text: str) -> str:
    return generate_audio_file(text)


def generate_batch(text_list: list) -> str:
    paths = [generate_audio_file(text) for text in text_list]

    zip_id = str(uuid.uuid4())
    zip_path = os.path.join(OUTPUT_DIR, f"{zip_id}.zip")

    with zipfile.ZipFile(zip_path, 'w') as zipf:
        for i, path in enumerate(paths):
            zipf.write(path, arcname=f"shayari_{i+1}.wav")

    return zip_path
