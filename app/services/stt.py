import whisper


class SpeechToTextService:
    def __init__(self, model_size: str = "small"):
        self.model = whisper.load_model(model_size)

    def transcribe(self, audio_path: str, language: str = "hi") -> str:
        result = self.model.transcribe(
            audio_path,
            language=language,
            task="transcribe",
            temperature=0.0,
            fp16=False
        )

        return result.get("text", "").strip()

