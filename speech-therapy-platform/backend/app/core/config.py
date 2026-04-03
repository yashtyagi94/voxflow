from pydantic_settings import BaseSettings
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]  # points to backend/

class Settings(BaseSettings):
    MONGODB_URI: str
    DATABASE_NAME: str
    GROQ_API_KEY: str

    class Config:
        env_file = BASE_DIR / ".env"
        env_file_encoding = "utf-8"

settings = Settings()
