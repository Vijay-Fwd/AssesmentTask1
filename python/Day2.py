
import csv
import json

# --------------------------------
# 1. Write and Read names.txt
# --------------------------------

names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]

with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

print("Names List:")

with open("names.txt", "r") as file:
    for number, name in enumerate(file, start=1):
        print(f"{number}. {name.strip()}")


# --------------------------------
# 2. Create and Read students.csv
# --------------------------------

students = [
    {"name": "Arun", "marks": 55},
    {"name": "Priya", "marks": 60},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 88},
    {"name": "Karthik", "marks": 45}
]

with open("students.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(students)

print("\nStudents scoring above 60:")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for student in reader:
        if int(student["marks"]) > 60:
            print(f"{student['name']} {student['marks']}")


# --------------------------------
# 3. Create and Read students.json
# --------------------------------

with open("students.json", "w") as file:
    json.dump(students, file, indent=2)

print("\nStudents JSON Data:")

with open("students.json", "r") as file:
    data = json.load(file)

    for student in data:
        print(student)


# --------------------------------
# 4. Handle Missing File
# --------------------------------

try:
    with open("missing.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("\nmissing.txt -> File not found")
