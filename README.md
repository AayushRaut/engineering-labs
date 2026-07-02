# 🧪 engineering-labs

> The hands-on companion to [**knowledge-base**](https://github.com/AayushRaut/knowledge-base).
> Every project here is a runnable, production-quality build that puts the theory
> from the knowledge base into practice.

[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)]()
[![Packaged with](https://img.shields.io/badge/env-uv-informational)]()
[![Style](https://img.shields.io/badge/lint-ruff-000000)]()

---

## What this is

A **monorepo of independent, self-contained AI-engineering projects**. Each
project has its own environment, dependencies, tests, Docker setup, and README —
you can clone one project and run it without the rest.

- **Theory** lives in [knowledge-base](https://github.com/AayushRaut/knowledge-base) (docs-only).
- **Practice** lives here (code-only).

## Repository layout

```
engineering-labs/
├── modules/            Module-wise mini projects (mirror the curriculum, 01–18)
├── portfolio/          Polished, resume-grade standalone projects
├── enterprise/         Larger, production-grade, multi-service systems
├── applications/       End-to-end apps: rag · agents · llm-apps · chatbots · multimodal
├── mlops/              MLOps/LLMOps reference implementations
├── deployment/         Docker · Kubernetes · cloud · serving examples
├── shared/             Installable common library (config, logging, clients)
├── templates/          Canonical project skeleton — copy to start a new project
├── datasets/sample/    Small committed sample data (large data is gitignored)
├── docs/               Repo-wide standards and documentation
├── scripts/            Tooling (project generator)
└── .github/            CI workflows and templates
```

See [`modules/`](modules/README.md) for the module index and
[`docs/PROJECT_STANDARDS.md`](docs/PROJECT_STANDARDS.md) for the per-project contract.

---

## Getting started

### 1. Install `uv` (one-time)

This repo uses [uv](https://docs.astral.sh/uv/) for fast, reproducible Python
environments. Install it once:

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

> No `uv`? Every project also ships a `requirements.txt`, so `python -m venv` +
> `pip install -r requirements.txt` works as a fallback.

### 2. Start a new project

```bash
python scripts/new_project.py "modules/01-python" csv-data-profiler
```

This copies the [template](templates/project-template/) into the target folder and
wires up the package name. Then:

```bash
cd modules/01-python/csv-data-profiler
uv sync          # create the env and install deps
uv run pytest    # run tests
```

---

## Project catalog

One row per project. (Populated as projects are added.)

| Project | Module | Type | Stack | Status |
|---------|--------|------|-------|--------|
| _(none yet — this is a fresh scaffold)_ | | | | |

Legend: 🟢 complete · 🟡 in progress · 🔴 planned

---

## Standards

Every project follows [`docs/PROJECT_STANDARDS.md`](docs/PROJECT_STANDARDS.md):
`src/` layout, type hints, tests, Docker, logging, config via env, and a README
with an architecture diagram. Contributions follow [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 Ayush Raut.
