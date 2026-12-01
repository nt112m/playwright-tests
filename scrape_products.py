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

    for name, price in zip(names, prices):
         print(name, price)
         browser.close()