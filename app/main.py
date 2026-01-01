import uuid
import shutil
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse

from app.core.database import SessionLocal
from app.models.conversation import Conversation
from app.services.pipeline import VoicePipeline
from app.services.tts import TextToSpeechService

app = FastAPI(
    title="AI Voice Agent API",
    version="1.0.0"
)

pipeline = VoicePipeline()
tts = TextToSpeechService()

BASE_DIR = Path(__file__).parent
TEMP_AUDIO_DIR = BASE_DIR / "audio" / "temp"
TEMP_AUDIO_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/process-audio")
async def process_audio(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")

    suffix = Path(file.filename).suffix
    temp_path = TEMP_AUDIO_DIR / f"{uuid.uuid4()}{suffix}"

    with temp_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db = SessionLocal()

    try:
        # AI pipeline (STT + LLM)
        result = pipeline.process_audio(str(temp_path))

        # Store text data
        db.add(
            Conversation(
                raw_text=result["raw_text"],
                normalized_english=result["normalized_english"],
                intent=result["intent"],
                reply_english=result["reply_english"],
            )
        )
        db.commit()

        # ElevenLabs TTS (NO extra LLM)
        hindi_text = pipeline.llm.translate_to_hindi(
            result["reply_english"]
            )

        # Hindi → speech
        audio_bytes = tts.speak(hindi_text)

        return StreamingResponse(
            content=iter([audio_bytes]),
            media_type="audio/mpeg",
            headers={
                "Content-Disposition": "attachment; filename=ai_reply.mp3"
            }
        )

    except Exception as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(exc))

    finally:
        db.close()
        if temp_path.exists():
            temp_path.unlink()
