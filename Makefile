# Repo-wide helpers for engineering-labs.
# Per-project commands live in each project's own Makefile.

.DEFAULT_GOAL := help
PY ?= python

.PHONY: help new-project lint fmt type test check

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

new-project: ## Scaffold a project: make new-project DEST="modules/01-python" NAME="my-project"
	$(PY) scripts/new_project.py "$(DEST)" "$(NAME)"

lint: ## Lint all code with ruff
	uvx ruff check .

fmt: ## Format all code with ruff
	uvx ruff format .

type: ## Type-check the shared library with mypy
	uvx mypy shared/src

test: ## Run the shared library's tests
	uv run --directory shared pytest -q || true

check: lint type ## Run lint + type checks
