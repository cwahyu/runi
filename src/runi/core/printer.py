# src/runi/core/printer.py

from typing import List


def strip_tags(entry: str) -> str:
    """Remove leading "[tag]" markers from an entry."""
    remaining = entry.strip()

    while remaining.startswith("["):
        end = remaining.find("]")
        if end == -1:
            break
        remaining = remaining[end + 1 :].strip()

    return remaining


def print_entries(entries: List[str]) -> None:
    """Print entries one per line with tags stripped."""
    for e in entries:
        print(strip_tags(e))
