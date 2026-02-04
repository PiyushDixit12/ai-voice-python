from fastapi import APIRouter, Body
from fastapi.responses import FileResponse
from src.services.voice_service import generate_single, generate_batch

router = APIRouter(prefix="/voice")


@router.post("/single")
def generate_single_voice(text: str = Body(..., embed=True)):
    path = generate_single(text)
    return FileResponse(path, media_type="audio/wav", filename="shayari.wav")


@router.post("/batch")
def generate_batch_voice(texts: list = Body(...)):
    zip_path = generate_batch(texts)
    return FileResponse(zip_path, media_type="application/zip", filename="shayari_batch.zip")
