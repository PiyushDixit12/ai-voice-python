from fastapi import FastAPI
from src.controllers.voice_controller import router as voice_router
from src.controllers.shayari_controller import router as shayari_router

app = FastAPI(title="Piyush Voice AI API")

app.include_router(voice_router,prefix="/voice")
app.include_router(shayari_router,prefix="/shayari")

@app.get("/")
def health():
    return {"status": "Voice AI running"}
