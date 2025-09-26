# Adesioni

A simple Python script that fetches membership data from a Google Sheet and converts it to JSON format.

## Usage

Set the required environment variables and run the script:

```bash
export SHEET_URL='https://docs.google.com/spreadsheets/d/your-sheet-id/edit'
export OUTPUT_FILE='adesioni.json'
python main.py
```

The script will:
1. Download data from the specified Google Sheet
2. Filter for confirmed memberships (`Confermato` = "Si")
3. Generate a JSON file with the processed data

## Requirements

- Python 3.x
- pandas
- requests

Install dependencies:
```bash
pip install pandas requests
```