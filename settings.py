from pathlib import Path

from pydantic import ValidationError, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent


class Settings(BaseSettings):
    OPENAI_API_KEY: SecretStr
    TAVILY_API_KEY: str
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


try:
    settings = Settings.model_validate({})
except ValidationError as e:
    raise RuntimeError(f"❌ Invalid environment configuration:\n{e}")
