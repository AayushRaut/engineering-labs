"""Typed settings for {{PROJECT_NAME}}.

If you add ``ai-shared`` as a dependency, subclass ``BaseAppSettings`` instead of
``BaseSettings`` to inherit the common fields.
"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Project configuration loaded from environment / .env."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "{{PROJECT_SLUG}}"
    log_level: str = "INFO"
    # Add project-specific settings here.


settings = Settings()
