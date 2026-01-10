
uv add fastapi
uv add --group dev pytest


uv run ruff check --fix
uv run ruff format
uv run mypy bourse_api
uv run pytest 


ruff check                  # Lint files in the current directory.
ruff check --fix            # Lint files in the current directory and fix any fixable errors.
ruff check --watch          # Lint files in the current directory and re-lint on change.
ruff check path/to/code/    # Lint files in `path/to/code`.


Tests