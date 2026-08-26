from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.tts_service import text_to_speech

router = APIRouter()

class AudioRequest(BaseModel):
    text: str

@router.post("/generate-audio")
async def generate_audio(request: AudioRequest):
    try:
        print("=" * 50)
        print("Generate Audio Request Received")
        print("Text length:", len(request.text))

        audio_path = text_to_speech(request.text)

        print("Generated audio:", audio_path)
        print("=" * 50)

        return {
            "audio_url": audio_path
        }

    except Exception as e:
        print("ERROR:", e)
        import traceback
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )