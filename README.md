# runi

> Search what you keep. Run what you need.

[![PyPI version](https://img.shields.io/pypi/v/runi-cli.svg)](https://pypi.org/project/runi-cli/)
[![Python versions](https://img.shields.io/pypi/pyversions/runi-cli.svg)](https://pypi.org/project/runi-cli/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/cwahyu/runi/blob/main/LICENSE)

**runi** turns your plain text into a fast, searchable command palette.

It scans your files, extracts useful lines, and helps you recall them instantly in your terminal.

## Why runi?

You probably have useful commands scattered across:

- `command.txt`
- notes
- random files
- past solutions you don't want to lose

You _could_ search everything with tools like ripgrep, but that often means too much noise, irrelevant results, and repeating the same search effort.

**runi** takes a different approach:

> It searches only what you intentionally keep.

- your files = knowledge source
- runi = clean, curated index
- fzf = interactive selection

```bash
runi | fzf
```

→ becomes your personal command palette.

In short:

- ripgrep → search everything
- runi → search what matters

> runi is a curated command recall tool, not a general search engine.

## Installation

Requires Python 3.11+.

Using uv:

```bash
uv tool install runi-cli
```

Or pipx / pip:

```bash
pipx install runi-cli
pip install runi-cli
```

From source:

```bash
git clone https://github.com/cwahyu/runi
cd runi
uv sync
```

## Quickstart

1. Keep a plain text file of commands, one per line:

   ```text
   # git
   [git] status --short
   [git][advanced] rebase -i HEAD~3
   git commit --amend --no-edit

   # python
   uv run pytest -q
   ```

2. Point runi at it (see [Configuration](#configuration)):

   ```toml
   root = "/Users/yourname/Data"
   pattern = "command.txt"
   ```

3. Search:

   ```bash
   runi git
   ```

   ```text
   git commit --amend --no-edit
   status --short
   rebase -i HEAD~3
   ```

Lines starting with `#` are skipped, `[tags]` are searchable but stripped from output, and the best match comes first.

## Usage

### Commands

| Command           | Description                       |
| ----------------- | --------------------------------- |
| `runi harvest`    | Show all entries                  |
| `runi search git` | Search entries                    |
| `runi git`        | Shortcut for `runi search git`    |
| `runi doctor`     | Show configuration and scan stats |
| `runi --version`  | Print the installed version       |

Multiple terms must be passed as one quoted string:

```bash
runi "git rebase"
```

### How entries work

- every non-empty line in a matched file is one entry
- lines starting with `#` are skipped, so you can use them as headings or notes
- duplicates are removed
- entries are sorted case-insensitively

### Tags

Prefix an entry with `[tag]` markers:

```text
[git][advanced] rebase -i HEAD~3
```

- tags make entries easier to find (`runi advanced`)
- tags are stripped from printed output, so results stay clean and pipe-friendly

### How search works

- every whitespace-separated term must match (in the text or the tags)
- results are ranked by score, highest first:
  - entry starts with a term: **+20**
  - exact tag match: **+15**
  - term appears in the text: **+10**
- ties keep alphabetical order

```bash
runi "git rebase"   # matches [git][advanced] rebase -i HEAD~3
```

## Recommended workflow: fzf

Use runi together with [fzf](https://github.com/junegunn/fzf).

Add this to your `.zshrc`:

```bash
rf() {
  local cmd
  cmd=$(runi "$*" | fzf --query "$*" --height 40% --border)

  if [[ -n "$cmd" ]]; then
    print -z "$cmd"
  fi
}
```

Now you can:

```bash
rf              # browse everything
rf git          # prefilter with "git"
rf ruff src     # prefilter with "ruff src"
```

→ select with arrows

→ inserted into your prompt

→ edit if needed

→ press Enter to run

`print -z` is zsh-only. On bash (4.4+), bind it to a key instead:

```bash
rf() {
  local cmd
  cmd=$(runi | fzf --height 40% --border)

  if [[ -n "$cmd" ]]; then
    READLINE_LINE="$cmd"
    READLINE_POINT=${#cmd}
  fi
}
bind -x '"\C-g": rf'
```

→ press Ctrl-G, pick an entry, and it lands on your prompt.

## Configuration

On first run, **runi** creates a config file. Its location depends on your OS:

| OS      | Path                                             |
| ------- | ------------------------------------------------ |
| macOS   | `~/Library/Application Support/runi/config.toml` |
| Linux   | `~/.config/runi/config.toml`                     |
| Windows | `%APPDATA%\runi\config.toml`                     |

Not sure? `runi doctor` prints the exact path.

Example:

```toml
# Root directory to scan (recursive)
root = "/Users/yourname/Data"

# File patterns — a single string or a list
pattern = ["command.txt", "*.md"]
```

### Supported patterns

- exact filename: `command.txt`
- glob: `*.txt`, `*.md`
- multiple: `["command.txt", "thought.txt"]`

Patterns are matched recursively, and every matched file is scanned.

Note: editing the shipped defaults never overwrites an existing config — the file is only created when missing.

## Doctor

Show configuration and scan info:

```bash
runi doctor
```

```text
Config file: /Users/yourname/Library/Application Support/runi/config.toml

Root: /Users/yourname/Data
Pattern: ['command.txt']

Files matched: 3
Total size: 12.4 KB
Estimated read time: ~0.00s

Note: Large patterns (e.g. '*.txt') may impact performance.
```

## Philosophy

- plain text first
- minimal and composable
- works well with existing tools
- no heavy abstraction

**runi** is useful if you:

- use the terminal frequently
- have commands you repeat but forget
- keep notes in plain text
- prefer simple tools over heavy systems

## Roadmap

- ranking by usage
- deeper fzf integration

See [CHANGELOG.md](https://github.com/cwahyu/runi/blob/main/CHANGELOG.md) for what has shipped.

## License

[MIT](https://github.com/cwahyu/runi/blob/main/LICENSE)
