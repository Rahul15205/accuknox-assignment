import requests
import matplotlib.pyplot as plt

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

# Create a bar chart
names = [student.get("name", "No Name") for student in data]
scores = [student.get("score", 0) for student in data]

avg_score = sum(scores) / len(scores) if scores else 0
print(f"Average Score: {avg_score:.2f}")

plt.figure(figsize=(10, 6))
plt.bar(names, scores, color='skyblue')
plt.xlabel('Students')
plt.ylabel('Scores')
plt.title('Student Scores')
plt.axhline(y=avg_score, color='r', linestyle='--', label=f'Average Score: {avg_score:.2f}')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("task2_scores/chart.png")
plt.show()