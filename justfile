default:
    @just --list

install:
    uv sync --all-groups

test:
    uv run pytest -v

lint:
    uv run ruff check .
    uv run ruff format --check .

fix:
    uv run ruff check --fix .
    uv run ruff format .

typecheck:
    uv run pyright

check: lint typecheck test
