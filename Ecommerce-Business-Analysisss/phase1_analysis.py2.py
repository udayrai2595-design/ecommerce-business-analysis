
import csv
from tkinter import Tk, filedialog

# Open file selection window
root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select E-commerce Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

if not file_path:
    print("No file selected!")
else:
    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    print("\n--- DATASET REPORT ---")
    print("Total Rows:", len(data))
    print("Total Columns:", len(data[0]))

    print("\nColumn Names:")
    for column in data[0].keys():
        print(column)

    print("\nFirst 5 Records:")
    for row in data[:5]:
        print(row)

    print("\n--- MISSING VALUES ---")
    for column in data[0].keys():
        missing = sum(
            1 for row in data
            if not row[column].strip()
        )
        print(column, ":", missing)

    print("\n--- DUPLICATES ---")
    records = [tuple(row.items()) for row in data]
    duplicates = len(records) - len(set(records))
    print("Duplicate Rows:", duplicates)

    print("\nDATASET ANALYSIS COMPLETED!")

