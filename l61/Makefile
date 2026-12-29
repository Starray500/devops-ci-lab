.PHONY: lint typecheck test e2e build ci

lint:
	uv run --locked ruff check .
	uv run --locked ruff format --check .

typecheck:
	uv run --locked mypy src tests

test:
	uv run --locked pytest -q -m "not slow"

e2e:
	uv run --locked pytest -q -m slow

build:
	uv build --wheel

ci: lint typecheck test e2e build
