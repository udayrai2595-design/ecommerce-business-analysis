
import csv
from pathlib import Path
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Original E-commerce Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

if not file_path:
    print("No file selected!")
else:
    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)
        columns = reader.fieldnames

    original_rows = len(data)

    unique_data = []
    seen = set()

    for row in data:
        record = tuple(row.items())

        if record not in seen:
            seen.add(record)
            unique_data.append(row)

    removed = original_rows - len(unique_data)

    # Step 2: Clean missing values and text
    for row in unique_data:

        for column in row:
            row[column] = row[column].strip()

        if not row["customer_segment"]:
            row["customer_segment"] = "Unknown"

        if not row["city"]:
            row["city"] = "Unknown"

        if not row["discount_pct"]:
            row["discount_pct"] = "0.0"

        row["region"] = row["region"].title()
        row["category"] = row["category"].strip().title()

    output_path = Path(file_path).with_name(
        "cleaned_ecommerce_dataset.csv"
    )

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(unique_data)

    print("\n--- DATA CLEANING REPORT ---")
    print("Original Rows:", original_rows)
    print("Duplicate Rows Removed:", removed)
    print("Final Rows:", len(unique_data))

    print("\nRemaining Missing Values:")

    for column in columns:
        missing = sum(
            1 for row in unique_data
            if not row[column]
        )
        print(column, ":", missing)

    print("\nCLEANING COMPLETED!")
    print("Saved File:", output_path)
