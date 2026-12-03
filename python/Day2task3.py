
import requests

# Base URL
BASE_URL = "https://jsonplaceholder.typicode.com"

# Function to explain HTTP status codes
def explain_status(code):
    messages = {
        200: "Success - Request completed successfully",
        201: "Created - Resource created successfully",
        400: "Bad Request - Invalid request",
        401: "Unauthorized - Authentication required",
        404: "Not Found - Resource not found",
        500: "Internal Server Error - Server problem"
    }

    return messages.get(code, "Unknown status code")


# 1. GET request - Fetch first 5 users
response = requests.get(f"{BASE_URL}/users", timeout=10)

if response.status_code == 200:
    users = response.json()

    print("FIRST 5 USERS")

    for user in users[:5]:
        print(
            f"{user['id']} - {user['name']} - {user['email']}"
        )


# 2. POST request - Create a new post
post_data = {
    "title": "Python Learning",
    "body": "Learning REST APIs using Python",
    "userId": 1
}

response = requests.post(
    f"{BASE_URL}/posts",
    json=post_data,
    timeout=10
)

created_post = response.json()

print(f"\nPOST: {response.status_code}, id: {created_post['id']}")


# 3. PUT request - Update complete post
put_data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated Body",
    "userId": 1
}

put_response = requests.put(
    f"{BASE_URL}/posts/1",
    json=put_data,
    timeout=10
)


# 4. PATCH request - Update partial post
patch_data = {
    "title": "Partially Updated Title"
}

patch_response = requests.patch(
    f"{BASE_URL}/posts/1",
    json=patch_data,
    timeout=10
)


# 5. DELETE request - Delete post
delete_response = requests.delete(
    f"{BASE_URL}/posts/1",
    timeout=10
)

print(
    f"PUT: {put_response.status_code} | "
    f"PATCH: {patch_response.status_code} | "
    f"DELETE: {delete_response.status_code}"
)


# 6. GET request - Check invalid post
response = requests.get(
    f"{BASE_URL}/posts/9999",
    timeout=10
)

if response.status_code == 404:
    print(f"GET /posts/9999 -> 404 Not found")


# 7. Explain status codes
print("\nSTATUS CODE EXPLANATION")

for code in [200, 201, 400, 401, 404, 500]:
    print(code, "-", explain_status(code))
