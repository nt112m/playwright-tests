# Playwright Test Automation & Data Extraction

Automated UI tests, API tests, and a web-to-database data pipeline for SauceDemo and JSONPlaceholder, built with Python, Playwright, pytest, and SQLite.

## What is included
- **UI & API Tests:** POM-based login, shopping cart, checkout flows, and API requests (GET, POST, DELETE, 404, parametrized).
- **Data Pipeline:** Scripts to scrape live product data (`scrape_products.py`), create a local SQLite database (`create_db.py`), clean and store records (`save_products.py`), and query the database (`query_products.py`).

## How to run
```bash
pip install pytest-playwright requests
playwright install

# Run tests & pipeline
pytest
python create_db.py && python save_products.py && python query_products.py
```
## Data quality project

A script uses Playwright to collect product names and prices from SauceDemo and stores them in a SQLite database. Pytest tests then check the data for duplicate products and invalid prices.

## Documentation

Manual QA documents (test plan, test cases, SDLC/STLC, Agile) are in the [docs](docs/) folder.

## Test Execution Report

![Test Report](docs/report.png)
