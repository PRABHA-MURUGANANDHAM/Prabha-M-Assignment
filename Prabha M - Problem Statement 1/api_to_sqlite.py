import sqlite3

api_data = [
    {"title": "Clean Code", "author": "Robert C. Martin", "year": 2008},
    {"title": "Deep Learning", "author": "Ian Goodfellow", "year": 2016},
    {"title": "Artificial Intelligence", "author": "Stuart Russell", "year": 2010}
]

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    title TEXT,
    author TEXT,
    year INTEGER
)
""")

for book in api_data:
    cursor.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (book["title"], book["author"], book["year"])
    )

conn.commit()

cursor.execute("SELECT * FROM books")
rows = cursor.fetchall()

print("\nBooks in Database:")
for row in rows:
    print(f"Title: {row[0]}, Author: {row[1]}, Year: {row[2]}")

conn.close()
