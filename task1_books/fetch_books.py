import requests
import sqlite3

try:
    res = requests.get("https://openlibrary.org/search.json", params={"q": "python", "limit": 5}, timeout=10)
    res.raise_for_status()  # Raise an error for bad responses
    data = res.json()
except requests.exceptions.RequestException as e:
    print(f"Error fetching data from Open Library API: {e}")
    raise SystemExit(1)

create_table_query = """
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER,
    UNIQUE (title, author)
)
"""
with sqlite3.connect("books.db") as conn:
    conn.execute(create_table_query)
    for book in data["docs"]:
        title = book.get("title", "No Title")
        author = book.get("author_name")
        if author:
            author = author[0]
        else:
            author = "Unknown Author"
        year = book.get("first_publish_year", None)

        insert_query = "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)"
        conn.execute(insert_query, (title, author, year))

    select_query = "SELECT * FROM books"
    print("Books in the database:")
    for row in conn.execute(select_query):
        print(row)



