PYTHON ?= python3

.PHONY: install env-check run-app format test

install:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -e .[dev]

env-check:
	PYTHONPATH=src $(PYTHON) scripts/env_check.py

run-app:
	PYTHONPATH=src streamlit run src/app/main.py

format:
	ruff check --fix

test:
	pytest
