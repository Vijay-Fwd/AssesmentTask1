
import csv
import json
import requests
import os

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
print("API Key loaded:", API_KEY is not None)


employees = []

with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Rows read:", len(employees))


with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)


high_earners = [
    emp for emp in employees if emp["salary"] > 50000
]

with open("high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=employees[0].keys()
    )

    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    # Print first 3 users
    for user in users[:3]:
        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )

    parsed_users = []

    for user in users:
        company_name = user.get("company", {}).get("name")
        city = user.get("address", {}).get("city")

        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "company": company_name,
            "city": city
        })

    with open("users.json", "w") as file:
        json.dump(parsed_users, file, indent=4)

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)


try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("404 request timed out")

except requests.exceptions.ConnectionError:
    print("404 connection failed")
