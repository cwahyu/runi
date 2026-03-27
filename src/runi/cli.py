# src/runi/cli.py

import sys
from pathlib import Path

from .cli_args import parse_args
from .config import get_config_file, load_config
from .core.harvest import harvest_entries
from .core.printer import print_entries
from .core.search import search_entries
from .core.transform import transform_entries


def main() -> None:

    argv = sys.argv[1:]

    KNOWN_COMMANDS = {"harvest", "search", "doctor"}

    # shortcut handling
    if argv and argv[0] not in KNOWN_COMMANDS and not argv[0].startswith("-"):
        argv = ["search", *argv]

    args = parse_args(argv)

    # doctor
    if args.command == "doctor":
        config_path = get_config_file()
        print(f"Config file: {config_path}")
        return

    # load config
    config = load_config()
    root = Path(config.get("root", "."))
    pattern = config.get("pattern", "command.txt")

    # pipeline
    entries = harvest_entries(root, pattern)
    entries = transform_entries(entries)

    if args.command == "search":
        entries = search_entries(entries, args.keyword)

    print_entries(entries)
