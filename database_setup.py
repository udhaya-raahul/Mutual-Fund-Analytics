import sqlite3
from pathlib import Path

Path("db").mkdir(exist_ok=True)

conn = sqlite3.connect("db/bluestock_mf.db")
conn.execute("PRAGMA foreign_keys = ON")

with open("sql/schema.sql", "r") as file:
    conn.executescript(file.read())

tables = conn.execute("""
    SELECT name FROM sqlite_master
    WHERE type='table'
""").fetchall()

print("Database created successfully!")

for table in tables:
    print(table[0])

print("Total tables:", len(tables))

conn.close()