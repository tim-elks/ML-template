.PHONY: help install dev-install test test-unit test-integration lint format type-check clean docs docker-build docker-run profile pre-commit

help:
	@echo "Available commands:"
	@echo "  install           Install production dependencies"
	@echo "  dev-install       Install development dependencies"
	@echo "  test              Run all tests with coverage"
	@echo "  test-unit         Run unit tests only"
	@echo "  test-integration  Run integration tests only"
	@echo "  lint              Run ruff linter"
	@echo "  format            Format code with ruff"
	@echo "  type-check        Run mypy type checker"
	@echo "  pre-commit        Run pre-commit hooks"
	@echo "  clean             Remove build artifacts"
	@echo "  docs              Build and serve documentation"
	@echo "  docker-build      Build Docker image"
	@echo "  docker-run        Run Docker container"
	@echo "  profile           Run profiler"

install:
	pip install -e .

dev-install:
	pip install -e ".[dev,ml,docs]"
	pre-commit install

test:
	pytest --cov=src --cov-report=term-missing --cov-report=html --cov-report=xml

test-unit:
	pytest -m unit --cov=src

test-integration:
	pytest -m integration

lint:
	ruff check .

format:
	ruff format .
	ruff check --select I --fix .

type-check:
	mypy src

pre-commit:
	pre-commit run --all-files

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf build dist .coverage htmlcov .pytest_cache .mypy_cache .ruff_cache

docs:
	cd docs && mkdocs serve

docker-build:
	docker build -t ml-template:latest -f docker/Dockerfile .

docker-run:
	docker-compose -f docker/docker-compose.yml up

profile:
	python scripts/profile.py
