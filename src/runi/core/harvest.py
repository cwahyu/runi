# src/runi/core/harvest.py

from pathlib import Path
from typing import List

from .files import find_files, read_lines


def harvest_entries(root: Path, pattern: str) -> List[str]:
    files = find_files(root, pattern)
    return read_lines(files)
