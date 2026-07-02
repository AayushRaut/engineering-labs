# ai-shared

> Reusable, dependency-light utilities shared across engineering-labs projects.

**Status:** 🟢 Ready · **Last reviewed:** 2026-07-02

---

## What's inside

| Module | Provides |
|--------|----------|
| `ai_shared.config` | `BaseAppSettings` — typed settings from env / `.env` (subclass per project). |
| `ai_shared.logging_utils` | `configure_logging()` and `get_logger()` for consistent logs. |

## Use it in a project

Add it as a local dependency in the project's `pyproject.toml`:

```toml
[tool.uv.sources]
ai-shared = { path = "../../shared", editable = true }

[project]
dependencies = ["ai-shared"]
```

Then:

```python
from ai_shared import BaseAppSettings, configure_logging

class Settings(BaseAppSettings):
    openai_api_key: str = ""

settings = Settings()
configure_logging(settings.log_level)
```

## Develop

```bash
cd shared
uv sync --extra dev
uv run pytest
uv run mypy src
```

---

## Navigation

- 🏠 [engineering-labs Home](../README.md)
