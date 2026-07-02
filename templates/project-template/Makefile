.DEFAULT_GOAL := help

.PHONY: help setup run test lint fmt type check docker

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

setup: ## Create env and install deps
	uv sync --extra dev

run: ## Run the app
	uv run {{PACKAGE_NAME}}

test: ## Run tests
	uv run pytest -q

lint: ## Lint
	uvx ruff check .

fmt: ## Format
	uvx ruff format .

type: ## Type-check
	uv run mypy src

check: lint type test ## Lint + type + test

docker: ## Build the image
	docker build -t {{PROJECT_SLUG}} .
