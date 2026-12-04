# AccuKnox – AI Security Engineer Trainee Assignment

Rahul Kumar · github.com/Rahul15205

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Python 3.15. `sqlite3` and `csv` are part of Python's standard library.

---

## Task 1 – API data retrieval and storage

Fetches 5 books matching "python" from the Open Library Search API, saves each one's title, first author and first publish year in a `books` table in `books.db`, then prints every row from that table.

**Run**
```bash
python task1_books/fetch_books.py
```

**Sample output**
```
Books in the database:
(1, 'Learning Python', 'Mark Lutz', 1999)
(2, 'Python For Data Analysis', 'Wes McKinney', 2012)
(3, 'Fluent Python', 'Luciano Ramalho', 2015)
(4, 'Black Hat Python', 'Justin Seitz', 2014)
(5, 'Python Cookbook', 'Alex Martelli', 2002)
```

Running it again adds no duplicates: the table has a `UNIQUE (title, author)` constraint and rows are inserted with `INSERT OR IGNORE`.

---

## Task 2 – Data processing and visualization

Fetches student scores as JSON from a local HTTP server (`task2_scores/scores.json`), prints each student's score and the average (sum of scores ÷ number of students), and saves a bar chart of the scores with a dashed red line at the average to `task2_scores/chart.png`.

**Run** (two terminals)
```bash
cd task2_scores && python3 -m http.server 8000
```
```bash
python task2_scores/scores_chart.py
```

**Output**
```
Average Score: 86.33
```

![Student scores chart](task2_scores/chart.png)

---

## Task 3 – CSV data import to a database

Reads `name` and `email` from `task3_csv/users.csv` into a `users` table in `users.db`. Rows with an empty email are skipped, and a row whose email is already in the table is ignored (`email` is `UNIQUE`). The script counts inserted, empty and duplicate rows.

**Run**
```bash
python task3_csv/import_users.py
```

**First run**
```
Inserted: 2
Skipped (Empty): 1
Skipped (Duplicate): 1
```

**Second run**
```
Inserted: 0
Skipped (Empty): 1
Skipped (Duplicate): 3
```

---

## Assumptions

- Open Library is free, needs no API key, and returns title, author and publish year in one search request.
- There is no public API for student scores, so a mock JSON file served by `python3 -m http.server` stands in for one. The script still makes a real HTTP request to it.
- In Task 1 a book is identified by `(title, author)`. Open Library results have no simple stable ID, and the same title can exist by different authors.
- In Task 3 the email identifies a user, so a row without one is skipped, and a repeated email is ignored so the first record is kept rather than overwritten.
- If an API is down, slow or returns an error status, the request times out after 10 seconds or `raise_for_status()` fails; the script prints a clear error message and exits with code 1 instead of crashing with a traceback.

## Links

- **Most complex Python code:** [task1_books/fetch_books.py](task1_books/fetch_books.py)
  Calls a REST API with a timeout and error handling, stores the results in SQLite, and skips duplicates on re-runs.
- **Most complex database code:** [task3_csv/import_users.py](task3_csv/import_users.py)
  Uses a `UNIQUE` constraint with `INSERT OR IGNORE`, skips invalid rows, and counts inserted vs. skipped rows using `rowcount`.

I'm newer to Python. My day-to-day work is backend development in TypeScript (NestJS) with PostgreSQL and Prisma at ONI, where I design database schemas and REST APIs. That code belongs to the company and is private, so I can't link it here.