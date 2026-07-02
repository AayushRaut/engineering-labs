# Reproducible runtime for {{PROJECT_NAME}}.
# Uses the official uv image for fast, locked installs.
FROM python:3.12-slim

# Copy uv from its distroless image.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Install dependencies first (better layer caching).
COPY pyproject.toml ./
COPY uv.lock* ./
RUN uv sync --no-install-project --no-dev || true

# Copy source and install the project.
COPY . .
RUN uv sync --no-dev

# Do not bake secrets into the image; pass them at runtime with --env-file.
ENV PYTHONUNBUFFERED=1
CMD ["uv", "run", "{{PACKAGE_NAME}}"]
