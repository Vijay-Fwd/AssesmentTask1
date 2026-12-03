import pandas as pd

orders = pd.read_csv("orders.csv")
customers = pd.read_csv("customers.csv")

orders = orders.drop_duplicates()

median_value = orders["amount"].median()

orders["amount"] = orders["amount"].fillna(median_value)

orders["amount"] = pd.to_numeric(orders["amount"])
orders["order_id"] = orders["order_id"].astype(str)

inner = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="inner"
)

print("Inner join rows:", len(inner))
print(inner)


left = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="left"
)

no_orders = left[left["order_id"].isna()]

print("\nNo orders:")
print(", ".join(no_orders["name"]))

outer = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="outer",
    indicator=True
)

unmatched_orders = outer[outer["_merge"] == "left_only"]

print("\nOrder without customer:")
for customer_id in unmatched_orders["customer_id"]:
    print("customer_id", customer_id)
