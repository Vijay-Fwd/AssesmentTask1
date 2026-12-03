import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


print("1. API KEY REQUEST")

try:
    response = requests.get(
        "https://httpbin.org/headers",
        headers={"X-API-Key": API_KEY},
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    received_key = data.get("headers", {}).get("X-Api-Key")

    print("Server received key:", received_key)

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error. Please check your internet.")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


print("\n2. TIMEOUT REQUEST")

try:
    response = requests.get(
        "https://httpbin.org/delay/10",
        timeout=3
    )

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")

except requests.exceptions.ConnectionError:
    print("Connection error. Please check your internet.")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


print("\n3. HTTP ERROR HANDLING")

try:
    response = requests.get(
        "https://httpbin.org/status/500",
        timeout=5
    )

    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("Server error 500 handled")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")


print("\n4. NESTED JSON")

try:
    response = requests.get(
        "https://httpbin.org/json",
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    slideshow = data.get("slideshow", {})

    title = slideshow.get("title")
    author = slideshow.get("author")

    slides = slideshow.get("slides", [])

    result = {
        "title": title,
        "author": author,
        "slides": slides
    }

    with open("result.json", "w") as file:
        json.dump(result, file, indent=4)

    print("JSON data saved successfully!")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


print("\n5. SAFE GET WITH RETRIES")

def safe_get(url):

    for attempt in range(1, 4):

        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()

            print("Request successful!")
            return response

        except requests.exceptions.Timeout:
            print(f"Attempt {attempt}: Request timed out")

        except requests.exceptions.ConnectionError:
            print("Connection error. Please check your internet.")
            return None

        except requests.exceptions.HTTPError as e:
            print("HTTP error:", e)
            return None

    print("Maximum 3 attempts reached. Giving up.")
    return None



safe_get("https://httpbin.org/get")
