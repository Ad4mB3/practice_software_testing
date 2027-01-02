# Practice Software Testing – Hybrid Automation Framework

![Playwright Tests](https://github.com/Ad4mB3/practice_software_testing/actions/workflows/tests.yml/badge.svg)

Automated UI, API and database test suite built with **Python**, **Playwright** and **Pytest** using the **Page Object Model (POM)** pattern.

## Key Features
- **Hybrid authentication and data isolation:** UI tests register a fresh user through the REST API and inject the JWT token into browser `localStorage`.
- **Page Object Model:** locators and page actions are separated into `BasePage`, `HomePage`, `ProductPage` and `CheckoutPage`.
- **Backend validation:** checks orders through the `/invoices` API and registered users directly in MariaDB.
- **Security checks:** verifies that guests are redirected from a protected page and that an invalid token gets a `401`.
- **CI/CD:** GitHub Actions runs the tests on every push to `main` and saves traces on failure.

## Test Cases
See [TEST_CASES.md](TEST_CASES.md) for the list of test scenarios.

## How CI works
GitHub Actions starts a local copy of the Toolshop app with Docker, seeds its database and runs the UI, API and database tests against it.

## Run locally
1. Start [the app](https://github.com/testsmith-io/practice-software-testing) with `docker compose up -d` and seed it: `docker compose exec laravel-api php artisan migrate:fresh --seed`
2. In this project: `pip install -r requirements.txt` and `playwright install chromium`
3. Set the addresses (PowerShell):
   ```
   $env:BASE_URL="http://localhost:4200"
   $env:API_URL="http://localhost:8091"
   ```
   On macOS or Linux:
   ```bash
   export BASE_URL="http://localhost:4200"
   export API_URL="http://localhost:8091"
   ```
4. Run `pytest -v`

The database test needs the local Docker app. It is skipped when `API_URL` does not point to `localhost`.
