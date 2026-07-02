#!/usr/bin/env python3
"""Scaffold a new engineering-labs project from the canonical template.

Usage
-----
    python scripts/new_project.py <dest-dir> <project-name>

Example
-------
    python scripts/new_project.py modules/01-python csv-data-profiler

This copies ``templates/project-template/`` into ``<dest-dir>/<project-name>``,
renames the Python package, and fills in the ``{{PROJECT_NAME}}``,
``{{PROJECT_SLUG}}``, and ``{{PACKAGE_NAME}}`` tokens.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = REPO_ROOT / "templates" / "project-template"
TEXT_SUFFIXES = {
    ".md", ".toml", ".txt", ".py", ".yml", ".yaml", ".mmd",
    ".cfg", ".ini", ".env", ".example", ".gitignore", "",
}


def slug_to_package(slug: str) -> str:
    """`csv-data-profiler` -> `csv_data_profiler`."""
    return slug.replace("-", "_")


def slug_to_title(slug: str) -> str:
    """`csv-data-profiler` -> `Csv Data Profiler`."""
    return " ".join(word.capitalize() for word in slug.replace("_", "-").split("-"))


def render(text: str, *, name: str, slug: str, package: str) -> str:
    return (
        text.replace("{{PROJECT_NAME}}", name)
        .replace("{{PROJECT_SLUG}}", slug)
        .replace("{{PACKAGE_NAME}}", package)
        .replace("package_name", package)
    )


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2

    dest_dir, project_slug = argv
    project_slug = project_slug.strip().lower()
    package = slug_to_package(project_slug)
    name = slug_to_title(project_slug)

    target = (REPO_ROOT / dest_dir / project_slug).resolve()
    if not (REPO_ROOT / dest_dir).exists():
        print(f"error: destination folder '{dest_dir}' does not exist")
        return 1
    if target.exists():
        print(f"error: '{target}' already exists")
        return 1

    # Copy the template tree.
    shutil.copytree(TEMPLATE, target)

    # Rename the package directory.
    pkg_src = target / "src" / "package_name"
    if pkg_src.exists():
        pkg_src.rename(target / "src" / package)

    # Fill tokens in every text file.
    for path in target.rglob("*"):
        if path.is_file() and path.suffix in TEXT_SUFFIXES:
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            path.write_text(render(content, name=name, slug=project_slug, package=package), encoding="utf-8")

    rel = target.relative_to(REPO_ROOT)
    print(f"Created project: {rel}")
    print("\nNext steps:")
    print(f"  cd {rel}")
    print("  uv sync            # create env + install deps")
    print("  uv run pytest      # confirm the smoke test passes")
    print(f"  # then add a row for '{project_slug}' in the parent README and the root catalog")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
