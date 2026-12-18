import sqlite3
import pandas as pd

conn = sqlite3.connect("db/bluestock_mf.db")

with open("sql/queries.sql", "r") as file:
    queries = file.read().split(";")

for i, query in enumerate(queries, 1):
    if query.strip():
        print(f"\nQuery {i} Results:")
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))

conn.close()