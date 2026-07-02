"""Smoke tests for the shared library."""

from __future__ import annotations

import logging

from ai_shared import BaseAppSettings, configure_logging


def test_settings_defaults() -> None:
    settings = BaseAppSettings()
    assert settings.log_level == "INFO"
    assert settings.environment == "development"


def test_settings_env_override(monkeypatch) -> None:
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    settings = BaseAppSettings()
    assert settings.log_level == "DEBUG"


def test_configure_logging_is_idempotent() -> None:
    configure_logging("INFO")
    configure_logging("DEBUG")  # second call must not add a duplicate handler
    root = logging.getLogger()
    assert len(root.handlers) == 1
