# src/runi/version.py

import importlib.metadata
import tomllib
from pathlib import Path


def get_version() -> str:
    """Return the installed version, falling back to pyproject.toml."""
    try:
        return importlib.metadata.version("runi-cli")
    except importlib.metadata.PackageNotFoundError:
        pyproject = Path.cwd() / "pyproject.toml"
        if pyproject.exists():
            data = tomllib.loads(pyproject.read_text())
            return data["project"]["version"]

    return "0.0.0"
