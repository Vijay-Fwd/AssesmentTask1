
import pandas as pd
import numpy as np

df = pd.read_csv("employees.csv")

print("First 5 rows:")
print(df.head())

print("\nDataFrame Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

print("\nEmployee Names:")
print(df["name"])

print("\nName and Salary:")
print(df[["name", "salary"]])

chennai = df.loc[df["city"] == "Chennai", "name"]

print("\nChennai:", ", ".join(chennai))

print("\nUsing iloc:")
print(df.iloc[0:3, 1:3])

high_salary = df[df["salary"] > 50000]

print("\nSalary above 50000:", len(high_salary), "employees")

it_employees = df[df["department"] == "IT"]

print("IT department:", ", ".join(it_employees["name"]))

arr = np.arange(24)

reshaped = arr.reshape(2, 3, 4)

print("\nBonus Challenge:")
print("Reshaped array:")
print(reshaped)

print("Overall shape:", reshaped.shape)

print("Shape of each slice along axis 0:")
for i in range(reshaped.shape[0]):
    print("Slice", i + 1, ":", reshaped[i].shape)
