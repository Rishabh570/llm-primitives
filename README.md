# LLM Primitives

[![Python 3.13+](https://img.shields.io/badge/python-3.13+-3776AB?logo=python&logoColor=white)](https://python.org)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Checked with Pyright](https://microsoft.github.io/pyright/img/pyright_badge.svg)](https://microsoft.github.io/pyright/)

A collection of self-contained Python mini-projects, each demonstrating a foundational pattern for building with large language models. Each primitive lives under `src/llm_primitives/` and ships as its own CLI entry point.

---

## Primitives

| # | Name | Entry Point | Description |
|---|------|-------------|-------------|
| 01 | [Terminal Chatbot](#primitive-01--terminal-chatbot) | `aichat` | Multi-turn streaming CLI chatbot backed by the Anthropic API |

---

## Primitive 01 — Terminal Chatbot

A minimal, multi-turn chatbot that runs entirely in your terminal. It streams tokens from Claude as they arrive and maintains the full conversation history within a session.

### Features

- **Streaming output** — tokens are printed to the terminal as they are generated, not buffered until completion
- **Multi-turn memory** — the full conversation history is accumulated in-process and sent with each request
- **Model selection** — any `claude-*` model can be passed via `--model`; defaults to `claude-sonnet-4-6`
- **Readline-like input** — powered by [prompt-toolkit](https://github.com/prompt-toolkit/python-prompt-toolkit) for cursor movement, history, and paste handling
- **Clean exit** — `Ctrl-C` or `Ctrl-D` exits gracefully at any prompt

### Requirements

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (package manager and build backend)
- [just](https://github.com/casey/just) (optional task runner)
- An [Anthropic API key](https://console.anthropic.com/)

### Installation

```bash
# Clone the repo
git clone https://github.com/<your-org>/llm-primitives.git
cd llm-primitives

# Install all dependencies (including dev tools)
uv sync --all-groups

# Or with just
just install
```

### Configuration

The Anthropic adapter reads `ANTHROPIC_API_KEY` from the environment, which is the standard variable expected by the official SDK.

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

If you use [direnv](https://direnv.net/), place the export in a local `.envrc` file (already listed in `.gitignore`).

### Usage

```
aichat <command> [options]

Commands:
  chat    Start an interactive chat session

Options (chat):
  --model MODEL   Claude model to use (default: claude-sonnet-4-6)
  -h, --help      Show help and exit
```

**Start a session with the default model:**

```bash
aichat chat
```

**Use a different model:**

```bash
aichat chat --model claude-opus-4-8
```

**In-session controls:**

| Key | Action |
|-----|--------|
| `Enter` | Submit message |
| `Ctrl-C` / `Ctrl-D` | Exit the chat |
| Arrow keys, `Home`, `End` | Edit current input line |

---

## Development

### Toolchain

| Tool | Role |
|------|------|
| [uv](https://github.com/astral-sh/uv) | Dependency management, virtual environment, builds |
| [ruff](https://github.com/astral-sh/ruff) | Linting and formatting |
| [pyright](https://github.com/microsoft/pyright) | Static type checking (basic mode) |
| [pytest](https://docs.pytest.org/) + [pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio) | Test runner with async support |
| [pre-commit](https://pre-commit.com/) | Git hooks |
| [just](https://github.com/casey/just) | Task runner |

### Commands

```bash
just install    # uv sync --all-groups
just test       # run the test suite
just lint       # ruff check + format check (read-only)
just fix        # ruff check --fix + reformat in-place
just typecheck  # pyright
just check      # lint + typecheck + test (full CI gate)
```

All commands are also runnable directly via `uv run <tool>` without `just`.

### Project Structure

```
llm-primitives/
├── src/
│   └── llm_primitives/
│       ├── client.py                        # LLMProvider base class + provider factory
│       └── primitive_01_chatbot/
│           ├── adapters/
│           │   └── anthropic.py             # Anthropic streaming adapter
│           ├── commands/
│           │   └── chat.py                  # Interactive chat loop
│           └── cli.py                       # argparse entry point
├── pyproject.toml
├── justfile
└── uv.lock
```

### Running Checks Locally

Before opening a pull request, run the full check suite:

```bash
just check
```

This runs linting, type checking, and tests in sequence and mirrors what CI validates.

---

## Contributing

1. Fork the repository and create a branch from `main`.
2. Make your changes and ensure `just check` passes.
3. Open a pull request with a clear description of the change.

Please keep each primitive self-contained: changes to shared code in `client.py` should not break existing primitives.
