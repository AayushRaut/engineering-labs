# Project Standards

The contract every project in **engineering-labs** follows. Consistency is what
makes a many-project repo credible as a portfolio.

---

## 1. Layout

Each project is self-contained and uses the `src/` layout:

```
<project>/
├── README.md
├── pyproject.toml          # deps + build + tool config
├── requirements.txt        # pip fallback (kept in sync)
├── .env.example            # documents required config; real .env is gitignored
├── .gitignore
├── Dockerfile              # reproducible runtime
├── docker-compose.yml      # only if multi-service
├── Makefile                # standard commands
├── src/<package>/          # importable source
├── tests/                  # pytest
├── data/sample/            # tiny committed fixtures only
├── docs/architecture.md    # + architecture.mmd (Mermaid)
└── assets/screenshots/     # output/UI images for the README
```

Start from [`templates/project-template/`](../templates/project-template/) via
`scripts/new_project.py` — never hand-roll the structure.

## 2. Naming

- Project folders and package distribution names: `kebab-case`.
- Python package (import name): `snake_case`.
- Module folders mirror the curriculum numbering (`01-python` … `18-capstone`).

## 3. Environments & dependencies

- **uv** is the default (`uv sync`, `uv run`). Commit `uv.lock` for reproducibility.
- Every project also keeps a `requirements.txt` so pip users and Docker work.
- Reusable helpers come from the [`shared/`](../shared/README.md) `ai-shared`
  library rather than copy-paste.

## 4. Quality gates

| Gate | Tool | Command |
|------|------|---------|
| Lint + format | ruff | `uvx ruff check .` / `uvx ruff format .` |
| Types | mypy | `uv run mypy src` |
| Tests | pytest | `uv run pytest` |

`make check` runs them together. CI ([`.github/workflows/ci.yml`](../.github/workflows/ci.yml))
enforces them.

## 5. Configuration & secrets

- Config comes from environment variables / `.env` (12-factor).
- `.env.example` lists every required variable. **Never commit real secrets.**
- Never log secrets, API keys, or PII.

## 6. Data & models

- Commit only tiny sample fixtures under `data/sample/` or `datasets/sample/`.
- Large/raw data, model weights, and checkpoints are git-ignored — document how
  to obtain them in the project README. Use [DVC](https://dvc.org/) or release
  assets if versioning large files becomes necessary.

## 7. Documentation

Every project README has: a one-line pitch, an **architecture diagram** (Mermaid),
tech stack, a copy-paste **quickstart**, results/screenshots, and a link back to
the relevant [knowledge-base](https://github.com/AayushRaut/knowledge-base) lesson.

## 8. Containers

- Every runnable project ships a `Dockerfile`.
- Multi-service projects add `docker-compose.yml` (API + vector store + db, etc.).
- Secrets are passed at runtime (`--env-file`), never baked into the image.

## 9. Git & commits

- Branch per project/change; **Conventional Commits**.
- Use the repository owner's Git identity; no automated/AI attribution in commits.
- Update the parent folder `README.md` index and the root catalog in the same PR.

---

## Navigation

- 🏠 [engineering-labs Home](../README.md)
- 🧱 [Templates](../templates/README.md) · 🤝 [Contributing](../CONTRIBUTING.md)
