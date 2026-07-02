"""Shared utilities for engineering-labs projects.

Provides small, dependency-light helpers so individual projects don't
re-implement configuration loading and logging setup.
"""

from ai_shared.config import BaseAppSettings
from ai_shared.logging_utils import configure_logging

__all__ = ["BaseAppSettings", "configure_logging"]
__version__ = "0.1.0"
