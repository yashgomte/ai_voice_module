from app.services.stt import SpeechToTextService
from app.services.llm import LLMService


class VoicePipeline:
    def __init__(self):
        self.stt = SpeechToTextService(model_size="small")
        self.llm = LLMService()

    def process_audio(self, audio_path: str) -> dict:
        raw_text = self.stt.transcribe(audio_path)
        result = self.llm.process_text(raw_text)

        return {
            "raw_text": raw_text,
            "normalized_english": result["normalized_english"],
            "intent": result["intent"],
            "reply_english": result["reply_english"],
        }
