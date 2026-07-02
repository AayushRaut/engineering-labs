"""Typed application settings loaded from the environment.

Projects subclass :class:`BaseAppSettings` to add their own fields. Values are
read from environment variables and an optional ``.env`` file, so secrets never
live in code.
"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseAppSettings(BaseSettings):
    """Base settings every project can extend.

    Example
    -------
    >>> class Settings(BaseAppSettings):
    ...     openai_api_key: str = ""
    >>> settings = Settings()  # reads env / .env
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Common cross-project knobs.
    app_name: str = "engineering-labs-app"
    log_level: str = "INFO"
    environment: str = "development"  # development | staging | production
