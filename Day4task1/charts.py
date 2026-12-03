
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height:.2f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig("average_salary.png")

plt.show()



plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    edgecolor="black"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()

plt.savefig("salary_histogram.png")

plt.show()


plt.figure(figsize=(8, 5))

for department in df["department"].unique():

    dept_data = df[df["department"] == department]

    plt.scatter(
        dept_data["id"],
        dept_data["salary"],
        label=department
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

plt.legend(title="Department")

plt.tight_layout()

plt.savefig("employee_scatter.png")

plt.show()


months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    label="Monthly Sales"
)

plt.title("Monthly Sales January to June")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.legend()

plt.tight_layout()

plt.savefig("monthly_sales.png")

plt.show()

print("All four charts created successfully!")


