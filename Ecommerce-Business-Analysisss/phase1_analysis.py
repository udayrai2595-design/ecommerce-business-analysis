
import csv
from pathlib import Path
from collections import Counter

file_path = Path(__file__).with_name(
    "ecommerce_business_analysis_dataset.csv"
)

with open(file_path, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    data = list(reader)

print("TOTAL ROWS:", len(data))
print("TOTAL COLUMNS:", len(data[0]))

print("\nCOLUMN NAMES:")
for column in data[0].keys():
    print("-", column)

print("\nFIRST FIVE RECORDS:")
for row in data[:5]:
    print(row)

print("\nMISSING VALUES:")
for column in data[0].keys():
    missing = sum(
        1 for row in data
        if not row[column].strip()
    )
    print(column, ":", missing)

records = [tuple(row.items()) for row in data]
duplicate_count = len(records) - len(set(records))

print("\nDUPLICATE ROWS:", duplicate_count)

print("\nDATASET INSPECTION COMPLETED!")
