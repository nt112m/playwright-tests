import sqlite3

conn = sqlite3.connect("products.db")
cur = conn.cursor()

cur.execute("SELECT name, COUNT(*) FROM products GROUP BY name HAVING COUNT(*) > 1")
duplicates = cur.fetchall()

print("Duplicates found:", len(duplicates))
for row in duplicates:
    print(row)

cur.execute("SELECT name, price FROM products WHERE price IS NULL OR price <= 0")
bad_prices = cur.fetchall()

print("Invalid prices found:", len(bad_prices))
for row in bad_prices:
    print(row)

conn.close()

