from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from src.schemas.shayari_schema import ShayariRequest
from src.services.shayari_service import generate_shayari_voice

router = APIRouter()

@router.post("/generate")
def generate(req: ShayariRequest):
    audio_buffer = generate_shayari_voice(req)

    return StreamingResponse(
        audio_buffer,
        media_type="audio/wav",
        headers={
            "Content-Disposition": "attachment; filename=shayari.wav"
        }
    )
