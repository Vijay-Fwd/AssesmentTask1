import pandas as pd

# 1. Load orders.csv
df = pd.read_csv("orders.csv")

# 2. Find missing values
missing = df.isna().sum()

# 3. Find duplicate rows
duplicates = df.duplicated().sum()

print("Missing: amount", missing["amount"],
      "| Duplicates:", duplicates)

# 4. Remove duplicate rows
df = df.drop_duplicates()

# 5. Calculate median of amount
median_value = df["amount"].median()

print("Median used:", median_value)

# 6. Fill missing amount with median
df["amount"] = df["amount"].fillna(median_value)

# 7. Convert data types
df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)

# 8. Group by customer_id and aggregate
result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)

# 9. Print final result
print("\n", result)
