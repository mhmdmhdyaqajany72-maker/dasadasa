"""Validated environment configuration."""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Dasadasa"
    app_env: str = "local"
    app_debug: bool = False
    api_v1_prefix: str = "/api/v1"
    timezone: str = "UTC"
    database_url: str = "postgresql+asyncpg://dasadasa:dasadasa@localhost:5432/dasadasa"
    redis_url: str = "redis://localhost:6379/0"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    """Return one immutable-by-convention settings snapshot per process."""
    return Settings()
