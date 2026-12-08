import requests
import csv

print("")
URL = "https://jsonplaceholder.typicode.com/users"
try:
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status() # turns 4xx/5xx into an error
except requests.RequestException as err:
    print(f"API call failed: {err}")
    raise SystemExit(1)

users = resp.json()
print(f"Got {len(users)} users (status {resp.status_code})")

for u in users:
    print(f"- {u['name']:<25} {u['email']:<28} {u['company']['name']}")

import csv

with open("users.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "email", "company"])
    for u in users:
        writer.writerow([u["name"], u["email"], u["company"]["name"]])

print("")
print("Saved users.csv")
print("")