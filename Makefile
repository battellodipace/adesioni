SHEET_URL ?= https://docs.google.com/spreadsheets/d/1tsDog5nuTQirpdFMLblCAXucYjhfgpFKdh_WiLvnx40/edit?gid=0#gid=0
PYTHON = .venv/bin/python
OUTPUT_DIR = ../battellodipace.it/src/data

.PHONY: run install clean help

help:
	@echo "Available targets:"
	@echo "  run      - Fetch sheet data and generate adesioni.json"
	@echo "  install  - Install Python dependencies"
	@echo "  clean    - Remove generated JSON file"
	@echo "  help     - Show this help message"

run:
	SHEET_URL="$(SHEET_URL)" $(PYTHON) main.py

install:
	$(PYTHON) -m pip install pandas requests

clean:
	rm -f $(OUTPUT_DIR)/adesioni.json

.DEFAULT_GOAL := run