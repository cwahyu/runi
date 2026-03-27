# src/runi/core/search.py

from typing import List, Tuple


def extract_tags(entry: str) -> Tuple[List[str], str]:
    tags = []
    remaining = entry.strip()

    while remaining.startswith("["):
        end = remaining.find("]")
        if end == -1:
            break
        tag = remaining[1:end]
        tags.append(tag)
        remaining = remaining[end + 1 :].strip()

    return tags, remaining


def search_entries(entries: List[str], keyword: str | None) -> List[str]:
    if not keyword:
        return entries

    keyword = keyword.lower()

    result = []
    for e in entries:
        tags, text = extract_tags(e)

        if keyword in text.lower() or any(keyword in t.lower() for t in tags):
            result.append(e)

    return result
