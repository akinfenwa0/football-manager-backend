import sqlite3

connection = sqlite3.connect("football.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS players(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    position TEXT NOT NULL,
    rating INTEGER NOT NULL
)
""")

connection.commit()
connection.close()

print("Database created successfully!")
