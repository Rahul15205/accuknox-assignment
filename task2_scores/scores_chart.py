import requests

try:
    res = requests.get("http://localhost:8000/scores.json", timeout=10)
    res.raise_for_status()  # Raise an error for bad responses
    data = res.json()
except requests.exceptions.RequestException as e:
    print(f"Error fetching data from API: {e}")
    raise SystemExit(1)

for student in data:
    name = student.get("name", "No Name")
    value = student.get("score", 0)
    print(f"Name: {name}, Score: {value}")