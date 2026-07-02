"""Smoke test for {{PROJECT_NAME}}."""

from __future__ import annotations

from package_name.main import run


def test_run_returns_greeting() -> None:
    assert "Hello from" in run()
