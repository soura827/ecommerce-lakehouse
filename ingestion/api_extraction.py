
import requests
import json
import os

BASE_URL = "https://fakestoreapi.com"

def extract_data():
    # Create raw data directory
    os.makedirs("data/raw", exist_ok=True)

    # API endpoints
    endpoints = ["products", "users", "carts"]

    for endpoint in endpoints:
        url = f"{BASE_URL}/{endpoint}"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        # Save API response as JSON
        file_path = f"data/raw/{endpoint}.json"

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print(f"Extracted {len(data)} records from {endpoint}")

if __name__ == "__main__":
    extract_data()
