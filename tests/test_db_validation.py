import pytest
from playwright.sync_api import Playwright

from api.user_api import UserAPI
from config import API_URL
from db.db_client import DatabaseClient

pytestmark = [
    pytest.mark.db,
    pytest.mark.skipif("localhost" not in API_URL, reason="Needs the local Docker app and database"),
]


def test_user_registration_persists_in_database(playwright: Playwright):
    api_context = playwright.request.new_context()
    db = DatabaseClient()

    try:
        # 1. Create a user through the API
        email, password = UserAPI(api_context).register_user()

        # 2. Check the saved record directly in the database
        user_in_db = db.get_user_by_email(email)

        assert user_in_db is not None, "User was not saved in the database"
        assert user_in_db["first_name"] == "Adam"
        assert user_in_db["last_name"] == "Tester"
        assert user_in_db["email"] == email
        assert user_in_db["phone"] == "123456789"
        assert user_in_db["password"] != password, "Password is stored as plain text"
        assert user_in_db["password"].startswith("$2"), "Password is not a bcrypt hash"
    finally:
        db.close()
        api_context.dispose()
