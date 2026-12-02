import sqlite3
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    names = page.locator(".inventory_item_name").all_text_contents()
    prices = page.locator(".inventory_item_price").all_text_contents()
    browser.close()

conn = sqlite3.connect("products.db")
cur = conn.cursor()
cur.execute("DELETE FROM products")
for name, price in zip(names, prices):
    cur.execute("INSERT INTO products (name, price) VALUES (?, ?)", (name, float(price.replace("$", ""))))
conn.commit()
conn.close()
print("Saved", len(names), "products")