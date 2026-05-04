from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")

    langsmith_tracing: str = Field(default="false", alias="LANGSMITH_TRACING")
    langsmith_api_key: str = Field(default="", alias="LANGSMITH_API_KEY")
    langsmith_project: str = Field(
        default="langchain-structured-data-extraction-api",
        alias="LANGSMITH_PROJECT",
    )

    app_env: str = Field(default="development", alias="APP_ENV")
    model_name: str = Field(default="gpt-4o-mini", alias="MODEL_NAME")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()