import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS login_history(
id INTEGER PRIMARY KEY AUTOINCREMENT,
email TEXT,
login_time TEXT
)
""")

conn.commit()
conn.close()

print("Login History Table Created")