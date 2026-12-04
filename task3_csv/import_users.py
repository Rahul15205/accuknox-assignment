import csv
import sqlite3
with open("task3_csv/users.csv", newline="") as f:
    reader = csv.DictReader(f)
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (name TEXT NOT NULL, email TEXT NOT NULL UNIQUE)")
    inserted = 0
    skipped_empty = 0
    skipped_duplicate = 0
    for row in reader:
        email = row["email"].strip()
        if not email:
            skipped_empty += 1
            continue  # Skip rows with empty emails
        result = cursor.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (row["name"].strip(), email))
        if result.rowcount > 0:
            inserted += 1
        else:
            skipped_duplicate += 1
    conn.commit()

print(f"Inserted: {inserted}")
print(f"Skipped (Empty): {skipped_empty}")
print(f"Skipped (Duplicate): {skipped_duplicate}")

conn.close()