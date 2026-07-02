# Contributing to engineering-labs

This repo holds runnable AI-engineering projects. Consistency across many
projects is what keeps it a credible portfolio, so every project follows the same
standards.

> Read [`docs/PROJECT_STANDARDS.md`](docs/PROJECT_STANDARDS.md) first.

---

## Where a project goes

| Kind | Location |
|------|----------|
| Module-wise mini project | `modules/NN-<module>/<project>/` |
| Portfolio (resume-grade) | `portfolio/<project>/` |
| Enterprise / production system | `enterprise/<project>/` |
| End-to-end application | `applications/{rag,agents,llm-apps,chatbots,multimodal}/<project>/` |
| MLOps / LLMOps reference | `mlops/<project>/` |
| Deployment example | `deployment/<project>/` |

## Starting a project

```bash
python scripts/new_project.py "modules/01-python" my-project
```

This copies [`templates/project-template/`](templates/project-template/) and
renames the package. Then add a row for it in the parent folder's `README.md` and
in the root [catalog](README.md#project-catalog).

## Standards (enforced)

- **Layout:** `src/` layout, `pyproject.toml`, `tests/`, `README.md`, `docs/architecture.md`.
- **Quality:** `ruff` (lint+format), `mypy` (types), `pytest` (tests). Run `make check`.
- **Runnable:** a `Dockerfile`; `docker-compose.yml` if multi-service.
- **Config:** settings from environment; `.env.example` documents required vars.
- **No secrets, no large data/models committed** (see [.gitignore](.gitignore)).

## Branches & commits

- Branch per project/change: `add/<area>-<project>`, `fix/…`, `chore/…`.
- **Conventional Commits** (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`).
- Use the repository owner's Git identity. Do not add automated/AI attribution to commits.

## Pull request checklist

- [ ] Project lives in the correct folder and uses the template layout.
- [ ] `make check` passes (lint, types, tests).
- [ ] README has a pitch, architecture diagram, quickstart, and results.
- [ ] Parent `README.md` index and root catalog updated.
- [ ] No secrets or large binaries committed.
