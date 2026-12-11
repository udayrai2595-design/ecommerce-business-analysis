
import sqlite3
from pathlib import Path

db_path = Path(__file__).with_name("ecommerce.db")
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

query = """
SELECT
    customer_segment,
    COUNT(*) AS total_orders,
    SUM(quantity * unit_price_inr * (1 - discount_pct))
    AS total_revenue
FROM orders
WHERE order_status = 'Delivered'
GROUP BY customer_segment
ORDER BY total_revenue DESC;
"""

cursor.execute(query)

print("CUSTOMER SEGMENT ANALYSIS")

for row in cursor.fetchall():
    print(row)

connection.close()





