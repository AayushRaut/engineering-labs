# Templates

> The canonical project skeleton. **Every project starts here** so quality and
> layout stay consistent across the repo.

**Status:** 🟢 Ready · **Last reviewed:** 2026-07-02

---

## `project-template/`

A complete, runnable project skeleton implementing
[the project standards](../docs/PROJECT_STANDARDS.md):

```
project-template/
├── README.md              # pitch, architecture, quickstart, results
├── pyproject.toml         # deps + build + tool config (uv/pip)
├── requirements.txt       # pip fallback
├── .env.example           # config template
├── .gitignore
├── Dockerfile             # reproducible runtime (uv-based)
├── docker-compose.yml     # multi-service (delete if single container)
├── Makefile               # setup / run / test / lint / type / docker
├── src/package_name/      # source (renamed on generation)
│   ├── __init__.py
│   ├── config.py
│   └── main.py
├── tests/test_smoke.py
├── data/sample/           # tiny committed fixtures
├── docs/architecture.md   # + architecture.mmd (Mermaid source)
└── assets/screenshots/
```

Files contain `{{PROJECT_NAME}}`, `{{PROJECT_SLUG}}`, and `{{PACKAGE_NAME}}`
tokens that the generator fills in.

## Create a project from it

```bash
python scripts/new_project.py "modules/01-python" csv-data-profiler
# or
make new-project DEST="modules/01-python" NAME="csv-data-profiler"
```

---

## Navigation

- 🏠 [engineering-labs Home](../README.md)
- 📐 [Project Standards](../docs/PROJECT_STANDARDS.md)
