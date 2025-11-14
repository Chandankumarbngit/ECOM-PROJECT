import pandas as pd
import numpy as np
from faker import Faker
fake = Faker()

customers = pd.DataFrame({
    "id": range(1, 51),
    "name": [fake.name() for _ in range(50)],
    "email": [fake.email() for _ in range(50)],
    "join_date": [fake.date_this_decade() for _ in range(50)]
})

products = pd.DataFrame({
    "id": range(1, 21),
    "name": [fake.word().capitalize() for _ in range(20)],
    "category": np.random.choice(["Electronics", "Clothing", "Grocery"], 20),
    "price": np.random.randint(100, 2000, 20)
})

orders = pd.DataFrame({
    "id": range(1, 101),
    "customer_id": np.random.randint(1, 51, 100),
    "order_date": [fake.date_this_year() for _ in range(100)],
    "total_amount": np.random.randint(200, 5000, 100)
})

order_items = pd.DataFrame({
    "id": range(1, 201),
    "order_id": np.random.randint(1, 101, 200),
    "product_id": np.random.randint(1, 21, 200),
    "quantity": np.random.randint(1, 5, 200)
})

payments = pd.DataFrame({
    "id": range(1, 101),
    "order_id": range(1, 101),
    "method": np.random.choice(["UPI", "Card", "COD"], 100),
    "payment_date": [fake.date_this_year() for _ in range(100)],
    "status": np.random.choice(["Completed", "Pending"], 100)
})

customers.to_csv("data/customers.csv", index=False)
products.to_csv("data/products.csv", index=False)
orders.to_csv("data/orders.csv", index=False)
order_items.to_csv("data/order_items.csv", index=False)
payments.to_csv("data/payments.csv", index=False)

print("Synthetic data generated successfully!")