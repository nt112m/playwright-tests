import sqlite3

conn = sqlite3.connect("products.db")
cur = conn.cursor()
cur.execute("SELECT name, price FROM products")
for row in cur.fetchall():
    print(row)
conn.close()
