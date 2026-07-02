"""Consistent logging setup for engineering-labs projects.

Call :func:`configure_logging` once at application start. Configuration lives in
code here (not scattered), and the level is typically driven by settings/env.
"""

from __future__ import annotations

import logging
import sys

_DEFAULT_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"


def configure_logging(level: str = "INFO", *, fmt: str = _DEFAULT_FORMAT) -> None:
    """Configure the root logger once, idempotently.

    Parameters
    ----------
    level:
        Log level name (e.g. ``"INFO"``, ``"DEBUG"``). Case-insensitive.
    fmt:
        ``logging`` format string.
    """
    root = logging.getLogger()
    # Avoid duplicate handlers if called more than once (e.g. in tests).
    if root.handlers:
        root.setLevel(level.upper())
        return

    handler = logging.StreamHandler(stream=sys.stdout)
    handler.setFormatter(logging.Formatter(fmt))
    root.addHandler(handler)
    root.setLevel(level.upper())


def get_logger(name: str) -> logging.Logger:
    """Return a named logger. Never log secrets or full prompts with PII."""
    return logging.getLogger(name)
