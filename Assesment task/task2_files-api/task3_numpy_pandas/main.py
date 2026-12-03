
import os

os.makedirs("charts", exist_ok=True)

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# ==================================
# TASK 1: NUMPY
# ==================================

marks = np.array([
    [80, 75, 90],
    [70, 85, 80],
    [90, 95, 85],
    [60, 70, 75]
])

print("\n--- NUMPY ---")

print("Marks:\n", marks)

print("Shape:", marks.shape)

# Student averages (axis=1)
student_avg = np.mean(marks, axis=1)
print("Student averages:", student_avg)

# Subject averages (axis=0)
subject_avg = np.mean(marks, axis=0)
print("Subject averages:", subject_avg)

# Add 5 grace marks using broadcasting
grace_marks = marks + 5
print("Marks after grace:\n", grace_marks)

# Weighted scores using np.dot
weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(grace_marks, weights)

print("Weighted scores:", weighted_scores)


# ==================================
# TASK 2: PANDAS
# ==================================

print("\n--- PANDAS ---")

df = pd.read_csv("employees.csv")

print("\nOriginal Data:")
print(df)

# Display information
print("\nData Information:")
df.info()

print("\nDescription:")
print(df.describe())

print("\nUsing loc:")
print(df.loc[0:2, ["name", "department", "salary"]])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:4])

print("\nEmployees in IT:")
print(df[df["department"] == "IT"])




print("\n--- DATA CLEANING ---")


df = df.drop_duplicates()

df["salary"] = pd.to_numeric(
    df["salary"], errors="coerce"
)

median_salary = df["salary"].median()

df["salary"] = df["salary"].fillna(median_salary)

df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(int)

print("\nCleaned Data:")
print(df)

print("\nMissing values:")
print(df.isnull().sum())

print("Total employees:", len(df))
print("Median salary:", median_salary)




print("\n--- GROUPBY ---")

summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

print("\nDepartment Summary:")
print(summary)

print("\nHeadcount:")
for _, row in summary.iterrows():
    print(row["department"], int(row["headcount"]))


print("\n--- MERGE ---")

departments = pd.read_csv("departments.csv")

inner = pd.merge(
    departments,
    summary,
    on="department",
    how="inner"
)

print("\nINNER JOIN:")
print(inner)

left = pd.merge(
    departments,
    summary,
    on="department",
    how="left"
)

print("\nLEFT JOIN:")
print(left)

outer = pd.merge(
    departments,
    summary,
    on="department",
    how="outer",
    indicator=True
)

print("\nOUTER JOIN:")
print(outer)

no_employees = outer[
    outer["headcount"].isna()
]

print("\nDepartments with no employees:")
print(no_employees["department"].tolist())


os.makedirs("charts", exist_ok=True)

plt.figure(figsize=(8, 5))

plt.bar(
    summary["department"],
    summary["average_salary"],
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.savefig("charts/bar_chart.png")
plt.close()

print("\nBar Chart Insight:")
print("IT has the highest average salary among departments.")


plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    label="Employee Salary"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()

plt.savefig("charts/histogram.png")
plt.close()

print("\nHistogram Insight:")
print("The histogram shows how employee salaries are distributed.")


plt.figure(figsize=(8, 5))

for department, group in df.groupby("department"):
    plt.scatter(
        group["id"],
        group["salary"],
        label=department
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.savefig("charts/scatter_plot.png")
plt.close()

print("\nScatter Plot Insight:")
print("The scatter plot compares employee salaries across departments.")


months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    label="Monthly Sales"
)

plt.title("Monthly Sales Growth")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()

plt.savefig("charts/line_chart.png")
plt.close()

print("\nLine Chart Insight:")
print("Sales increased overall from January to June.")

print("\nAll 4 charts saved successfully!")
