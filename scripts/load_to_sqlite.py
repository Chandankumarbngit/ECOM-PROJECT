import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

files = {
    "customers": "data/customers.csv",
    "products": "data/products.csv",
    "orders": "data/orders.csv",
    "order_items": "data/order_items.csv",
    "payments": "data/payments.csv"
}

for table, file in files.items():
    df = pd.read_csv(file)
    df.to_sql(table, conn, if_exists="replace", index=False)

conn.close()
print("Data loaded into SQLite successfully!")