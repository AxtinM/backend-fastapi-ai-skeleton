from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str
    ENVIRONMENT: str
    API_PREFIX: str
    DEBUG: bool

    ALLOWED_ORIGINS: str
    CACHE_REDIS_URI: str

    DATABASE_URI: str
    DB_SCHEMA: str | None
    SQLALCHEMY_ECHO: bool
    SQLALCHEMY_POOL_SIZE: int
    SQLALCHEMY_MAX_OVERFLOW: int
    SQLALCHEMY_POOL_TIMEOUT: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def ROOT_PATH(self) -> Path:
        return Path(__file__).resolve().parent.parent


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
