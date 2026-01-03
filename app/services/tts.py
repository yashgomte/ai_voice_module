from io import BytesIO
from elevenlabs.client import ElevenLabs

from app.core.config import settings


class TextToSpeechService:
    def __init__(self):
        self.client = ElevenLabs(
            api_key=settings.elevenlabs_api_key
        )

    def speak(self, text: str) -> bytes:
        audio_stream = self.client.text_to_speech.convert(
            text=text,
            voice_id="ZmMj3zzbqPXpZPgBcZU8",  # samay
            model_id="eleven_multilingual_v2",      # ✅ FREE TIER MODEL
            output_format="mp3_44100_128"
        )

        audio_fp = BytesIO()
        for chunk in audio_stream:
            audio_fp.write(chunk)

        audio_fp.seek(0)
        return audio_fp.read()

