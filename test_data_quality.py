import sqlite3


def get_connection():
    return sqlite3.connect("products.db")


def test_no_duplicate_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, COUNT(*) FROM products GROUP BY name HAVING COUNT(*) > 1")
    duplicates = cur.fetchall()
    conn.close()
    assert len(duplicates) == 0


def test_no_invalid_prices():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, price FROM products WHERE price IS NULL OR price <= 0")
    bad_prices = cur.fetchall()
    conn.close()
    assert len(bad_prices) == 0