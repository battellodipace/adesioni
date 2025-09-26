#!/usr/bin/env python3

import os
import sys
import json
import hashlib
import re
import pandas as pd
import requests
from io import BytesIO


def get_hash_id(name, length=5):
    """Generate a hash ID from the association name"""
    hash_obj = hashlib.md5(name.encode('utf-8'))
    return hash_obj.hexdigest()[:length]

def extract_sheet_id(url):
    """Extract Google Sheet ID from various URL formats"""
    pattern = r'/spreadsheets/d/([a-zA-Z0-9-_]+)'
    match = re.search(pattern, url)
    if match:
        return match.group(1)
    return None

def fetch_google_sheet(sheet_id):
    """Fetch data from Google Sheets as CSV"""
    export_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&gid=0"
    response = requests.get(export_url)
    response.raise_for_status()
    return response.content

def main():
    sheet_url = os.environ.get('SHEET_URL')
    if not sheet_url:
        print("Error: SHEET_URL environment variable not found", file=sys.stderr)
        print("Please set SHEET_URL to your Google Sheets URL", file=sys.stderr)
        print("Example: export SHEET_URL='https://docs.google.com/spreadsheets/d/...'", file=sys.stderr)
        sys.exit(1)

    output_file = os.environ.get('OUTPUT_FILE')
    if not output_file:
        print("Error: OUTPUT_FILE environment variable not found", file=sys.stderr)
        print("Please set OUTPUT_FILE to the output JSON file path", file=sys.stderr)
        print("Example: export OUTPUT_FILE='adesioni.json'", file=sys.stderr)
        sys.exit(1)

    sheet_id = extract_sheet_id(sheet_url)
    if not sheet_id:
        print(f"Error: Could not extract sheet ID from URL: {sheet_url}", file=sys.stderr)
        print("Make sure the URL is a valid Google Sheets URL", file=sys.stderr)
        sys.exit(1)

    print("Fetching data from Google Sheet...")
    csv_data = fetch_google_sheet(sheet_id)

    df = pd.read_csv(BytesIO(csv_data))

    df.columns = ['Nome', 'Presidio', 'Confermato', 'Note'] + list(df.columns[4:])

    filtered_df = df[df['Confermato'] == 'Si'].copy()

    result = []
    for _, row in filtered_df.iterrows():
        association = {
            "id": get_hash_id(row['Nome']),
            "nome": row['Nome'],
            "presidio": row['Presidio']
        }
        result.append(association)

    output_dir = os.path.dirname(output_file)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"Successfully created {output_file} with {len(result)} associations")
    print(f"Sample entry: {result[0] if result else 'No entries'}")

if __name__ == "__main__":
    main()