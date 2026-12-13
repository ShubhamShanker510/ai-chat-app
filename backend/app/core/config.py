from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# config.py -> core -> app -> backend -> repo root (where .env lives)
ROOT_ENV_FILE = Path(__file__).resolve().parents[3] / ".env"


class Settings(BaseSettings):
    # Real environment variables override values from .env.
    # extra="ignore": .env also holds settings for later milestones (DB, JWT, LLM)
    # that this class doesn't declare yet; don't fail on them.
    model_config = SettingsConfigDict(env_file=ROOT_ENV_FILE, extra="ignore")

    app_env: str = "development"


@lru_cache
def get_settings() -> Settings:
    # Cached so .env is read once, not on every request.
    return Settings()
