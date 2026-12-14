# AGENTS.md

`runi` is a small Python CLI published as `runi-cli` (command: `runi`). It scans user-configured text files, extracts non-empty lines (skipping lines that start with `#`, i.e. comments/headings), and searches them with optional tags. Package code is in `src/runi` (`core/` holds pure pipeline functions); tests mirror it under `tests/`.

## Commands

- `uv sync` — install the package and dev dependencies into `.venv`.
- `uv run pytest` — full test suite (pytest).
- `uv run pytest tests/core/test_search.py::test_search_ranking` — run one test.
- `uv run pre-commit run ruff-check --all-files` and `uv run pre-commit run ruff-format --all-files` — lint/format. Ruff is configured in `pyproject.toml`: line length 88, rules `E,F,I`.
- `uv run pre-commit run --all-files` — the full gate; runs ruff, file hygiene, then pytest. There is no CI job for tests/lint, only the release workflow.
- `uv run runi doctor` — print the resolved config, matched file count, size, and a read-time estimate.

`pyproject.toml` declares `requires-python >=3.11` because `config.py` and `version.py` import stdlib `tomllib` (3.11+). Release builds use Python 3.12.

## Architecture notes

- `src/runi/cli.py:main()` reads `sys.argv` directly rather than accepting an argv argument; tests replace `sys.argv` (see `tests/test_cli.py`). The pipeline is harvest → transform (dedupe + case-insensitive sort) → search → print.
- `cli_args.py` defines argparse subcommands, but `cli.py` keeps a separate `KNOWN_COMMANDS` set. Register any new command in both; otherwise the first non-flag argument is rewritten to `search <arg>`.
- Entries may start with `[tag]` markers (e.g. `[git][advanced] rebase -i`). Search requires every whitespace-separated term and scores text match 10, prefix match 20, exact tag match 15, returning highest score first. `print_entries` strips leading tags from output.
- Config is a user-global TOML (`root`, `pattern` string or list) loaded through `platformdirs`, not from the repo. `ensure_config()` copies `src/runi/config_default.toml` only when the file does not exist, so editing the default never updates existing configs. On macOS the path is `~/Library/Application Support/runi/config.toml`; the README's `~/.config/runi/config.toml` reflects Linux.
- There is no `conftest.py` or config isolation. `tests/test_config.py` and CLI tests create/read the real user config file; keep that in mind before asserting on config values, and add a fixture if true isolation is needed.
- Source and test files begin with a `# path/to/file` comment. These headers are maintained manually; keep them in place when editing or adding files.

## Packaging and release

- Package data is declared explicitly in `[tool.hatch.build.targets.wheel].include` in `pyproject.toml` (currently `src/runi/config_default.toml`). If you add another data file, confirm it appears in `uv build` output and add it to that list if needed.
- To release: bump the version in `pyproject.toml` and `CHANGELOG.md`, then push a matching `v*` tag. `.github/workflows/release.yml` builds on Python 3.12, runs `twine check`, and publishes to PyPI via `uv publish` (OIDC trusted publishing).
