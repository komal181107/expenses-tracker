import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

try:
    cursor.execute(
        "ALTER TABLE expenses ADD COLUMN date TEXT"
    )
    print("Date column added")
except:
    print("Date column already exists")

conn.commit()
conn.close()