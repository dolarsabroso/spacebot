from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    deepgram_api_key: str = ""
    groq_api_key: str = ""
    audio_device_name: str = ""
    audio_input_sample_rate: int = 48_000
    deepgram_language: str = "es"
    deepgram_model: str = "nova-3"
    groq_model: str = "openai/gpt-oss-20b"
    min_utterance_chars: int = Field(default=40, ge=1)
    suggestion_cooldown_seconds: float = Field(default=20, ge=0)
    character_path: Path = Path("character.json")

    def require_groq(self) -> None:
        if not self.groq_api_key:
            raise ValueError("Falta GROQ_API_KEY en .env")

    def require_live_keys(self) -> None:
        self.require_groq()
        if not self.deepgram_api_key:
            raise ValueError("Falta DEEPGRAM_API_KEY en .env")

