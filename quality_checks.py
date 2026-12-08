import sqlite3

conn = sqlite3.connect("products.db")
cur = conn.cursor()

cur.execute("SELECT name, COUNT(*) FROM products GROUP BY name HAVING COUNT(*) > 1")
duplicates = cur.fetchall()

print("Duplicates found:", len(duplicates))
for row in duplicates:
    print(row)

conn.close()

