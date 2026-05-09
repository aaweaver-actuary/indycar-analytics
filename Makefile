lint:
	uv run ruff check --fix src/
	uv run ruff format src/
	uv run ty check src/

test: 
	uv run pytest -v tests/
	uv run pytest -v src/

coverage:
	uv run pytest \
		--cov=src/ \
		--cov-report=term-missing \
		--fail-under=99 \
		tests/ \
		src/

check: lint test coverage
