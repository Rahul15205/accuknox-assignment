import requests

res = requests.get("https://openlibrary.org/search.json", params={"q": "python", "limit": 5}, timeout=10)

res.raise_for_status()  # Raise an error for bad responses
data = res.json()

for book in data["docs"]:
    title = book.get("title", "No Title")
    author = book.get("author_name", ["Unknown Author"])[0]
    year = book.get("first_publish_year", "Unknown Year")
    print(f"Title: {title}, Author: {author}, Year: {year}")


