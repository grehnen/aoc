# Show available recipes
default:
    @just --list

# Run a solution on its examples, then its input: `just run 2024 12`, `just run -t` for today's, or `just run` for the last modified one (`--no-examples` skips examples)
run *args:
    @uv run run-day {{args}}

# Like `run`, but under PyPy (solutions that import numpy won't work)
pypy *args:
    @UV_PROJECT_ENVIRONMENT=.venv-pypy uv run -q --no-dev --python pypy3.12 run-day {{args}}

# Create a new day from the template, e.g. `just new 2025 13`
new year day:
    uv run new-day {{year}} {{day}}

# Add an empty example file for the last modified solution (or `-t`, or `<year> <day>`)
example *args:
    @uv run new-example {{args}}

# Lint (with autofix) and format
lint:
    uv run ruff check --fix
    uv run ruff format

# Check lint and formatting without changing files
check:
    uv run ruff check
    uv run ruff format --check
