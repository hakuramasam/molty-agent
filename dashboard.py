import sqlite3

conn = sqlite3.connect("memory.db")

for row in conn.execute(
"SELECT action, AVG(reward) FROM experience GROUP BY action"
):
    print(row)
