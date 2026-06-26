import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
id INTEGER PRIMARY KEY AUTOINCREMENT,
email TEXT,
category TEXT,
description TEXT,
amount REAL
)
""")

conn.commit()
conn.close()

print("Expense Table Created")