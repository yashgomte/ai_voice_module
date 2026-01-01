from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()


class Settings(BaseModel):
    app_name: str = os.getenv("APP_NAME", "AI Voice Agent")
    env: str = os.getenv("ENV", "development")

    database_url: str = os.getenv("DATABASE_URL")
    gemini_api_key: str = os.getenv("GEMINI_API_KEY")
    elevenlabs_api_key: str = os.getenv("ELEVENLABS_API_KEY")

settings = Settings()
