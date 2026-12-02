# Practice Software Testing – Hybrid Automation Framework

![Playwright Tests](https://github.com/Ad4mB3/practice_software_testing/actions/workflows/tests.yml/badge.svg)

Automated E2E, API, and security test suite built with **Python**, **Playwright**, and **Pytest** using the **Page Object Model (POM)** pattern.

## Key Features
- **Hybrid Authentication & Data Isolation:** Dynamically registers a fresh user via REST API (`POST /users/register`) and injects the JWT auth token directly into browser `localStorage` before UI tests.
- **Classic Page Object Model:** Clean separation of locators and page actions (`BasePage`, `HomePage`, `ProductPage`, `CheckoutPage`, `LoginPage`).
- **Backend Validation:** Verifies order persistence directly against the `/invoices` API endpoint.
- **Security Testing:** Validates unauthorized UI route protection and API `401` responses for missing/invalid tokens.
- **CI/CD:** Automated execution on every push via GitHub Actions with failure trace artifacts.

## Setup & Run
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -v
