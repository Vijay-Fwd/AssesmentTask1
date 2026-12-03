

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 500, 1000, cap=6000))



class InvalidSalaryError(Exception):
    pass



class Employee:

    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"



class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )



try:
    emp = Employee("Vijay", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")



employees = [
    {"name": "Arun", "salary": 30000, "city": "Chennai"},
    {"name": "Priya", "salary": 45000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Bangalore"},
    {"name": "Divya", "salary": 75000, "city": "Chennai"},
    {"name": "Karthik", "salary": 90000, "city": "Mumbai"},
    {"name": "Meena", "salary": 52000, "city": "Bangalore"},
    {"name": "Suresh", "salary": 68000, "city": "Chennai"},
    {"name": "Anitha", "salary": 48000, "city": "Mumbai"}
]



above_50000 = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", above_50000)



updated_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)

print("10% Raise:", updated_salaries)



chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [emp["name"] for emp in chennai_employees]

print("Chennai:", chennai_names)



print("Loop Output:")

for emp in employees:

    salary = emp["salary"]

    if salary == 0:
        continue

    if salary > 85000:
        break

    print(emp["name"], salary)



manager = Manager("Vijay", 80000, 5)

print("Manager Details:", manager.get_details())
print("Annual Salary:", manager.annual_salary())

