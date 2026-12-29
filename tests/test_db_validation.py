import time
from playwright.sync_api import Playwright
from db.db_client import DatabaseClient

def test_user_registration_persists_in_database(playwright: Playwright):
    api = playwright.request.new_context(base_url="http://localhost:8091")
    db = DatabaseClient()

    email = f"adam_db_{int(time.time() * 1000)}@test.com"

    try:
        # 1. Vytvoříme uživatele přes lokální API (Docker)
        response = api.post(
            "/users/register",
            data={
                "first_name": "Adam",
                "last_name": "Tester",
                "address": {
                    "street": "Testovaci 1",
                    "city": "Praha",
                    "state": "Praha",
                    "country": "CZ",
                    "postal_code": "11000",
                },
                "phone": "123456789",
                "dob": "2000-01-01",
                "password": "Playwright_Qa2026#",
                "email": email,
            },
        )
        assert response.status == 201, f"API chyba ({response.status}): {response.text()}"

        # 2. Ověříme přímo v SQL databázi, že se záznam uložil
        user_in_db = db.get_user_by_email(email)

        assert user_in_db is not None, "Uživatel se vůbec neuložil do databáze!"
        assert user_in_db["first_name"] == "Adam"
        assert user_in_db["last_name"] == "Tester"
        assert user_in_db["email"] == email
        assert user_in_db["password"] != "Playwright_Qa2026#"
        assert user_in_db["phone"] == "123456789"


    finally:
        db.close()
        api.dispose()