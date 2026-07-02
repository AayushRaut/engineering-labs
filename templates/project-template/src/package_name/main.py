"""Entry point for {{PROJECT_NAME}}."""

from __future__ import annotations

import logging

from package_name.config import settings

logger = logging.getLogger(__name__)


def run() -> str:
    """Core logic. Replace with the real implementation.

    Kept as a pure function so it is trivial to unit-test.
    """
    return f"Hello from {settings.app_name}"


def main() -> None:
    """Console entry point (wired in pyproject `[project.scripts]`)."""
    logging.basicConfig(level=settings.log_level.upper())
    logger.info(run())


if __name__ == "__main__":
    main()
