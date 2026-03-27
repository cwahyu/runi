# src/runi/core/search.py

from typing import List


def search_entries(entries: List[str], keyword: str | None) -> List[str]:
    if not keyword:
        return entries

    keyword = keyword.lower()
    return [e for e in entries if keyword in e.lower()]
