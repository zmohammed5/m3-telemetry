.PHONY: help install install-dev test lint format clean run dashboard analyze setup-pi

help:
	@echo "BMW M3 DAQ System - Available Commands"
	@echo "======================================"
	@echo "make install         - Install the package"
	@echo "make install-dev     - Install package with development dependencies"
	@echo "make test            - Run test suite"
	@echo "make lint            - Run code linters"
	@echo "make format          - Format code with black and isort"
	@echo "make clean           - Remove build artifacts and caches"
	@echo "make run             - Start data acquisition"
	@echo "make dashboard       - Start web dashboard"
	@echo "make analyze         - Analyze latest session"
	@echo "make setup-pi        - Run Raspberry Pi setup script"

install:
	pip install -e .

install-dev:
	pip install -e .[dev,hardware]

test:
	pytest tests/ -v --cov=src --cov-report=xml --cov-report=term

lint:
	flake8 src/ tests/ --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 src/ tests/ --count --exit-zero --max-complexity=10 --max-line-length=100 --statistics
	black --check src/ tests/
	isort --check-only src/ tests/

format:
	black src/ tests/
	isort src/ tests/

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.py~" -delete
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf build
	rm -rf dist
	rm -rf *.egg-info

run:
	python3 src/main.py

dashboard:
	python3 src/dashboard/app.py

analyze:
	python3 scripts/analyze_session.py --latest

setup-pi:
	sudo bash scripts/setup.sh
