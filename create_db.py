import sqlite3

conn = sqlite3.connect("products.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS products (name TEXT, price REAL)")
conn.commit()
conn.close()
print("Table created")