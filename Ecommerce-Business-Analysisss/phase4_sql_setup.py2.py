
import csv
import sqlite3
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Cleaned E-commerce Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

if not file_path:
    print("No file selected!")

else:
    connection = sqlite3.connect("ecommerce.db")
    cursor = connection.cursor()

    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames

        cursor.execute("DROP TABLE IF EXISTS orders")

        column_sql = ", ".join(
            f'"{column}" TEXT' for column in columns
        )

        cursor.execute(
            f"CREATE TABLE orders ({column_sql})"
        )

        placeholders = ", ".join(
            ["?"] * len(columns)
        )

        insert_sql = (
            f"INSERT INTO orders VALUES ({placeholders})"
        )

        for row in reader:
            cursor.execute(
                insert_sql,
                [row[column] for column in columns]
            )

    connection.commit()

    cursor.execute("SELECT COUNT(*) FROM orders")
    total = cursor.fetchone()[0]

    print("DATABASE CREATED SUCCESSFULLY!")
    print("Total Records:", total)
    print("Table Name: orders")
    print("Database: ecommerce.db")

    connection.close()
