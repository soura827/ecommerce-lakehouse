
import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def extract_csv(file_name):
    file_path = DATA_DIR / file_name

    with open(file_path, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        # Find the actual header, skipping blank lines
        headers = next(row for row in reader if row)

        # Read records and skip blank lines
        records = [
            dict(zip(headers, row))
            for row in reader
            if row
        ]

    return records
