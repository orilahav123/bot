import sqlite3

conn = sqlite3.connect("memories.db")
cur = conn.cursor()

for row in cur.execute("SELECT * FROM memories"):
    print(row)