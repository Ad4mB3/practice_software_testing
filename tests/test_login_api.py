from playwright.sync_api import Playwright
from api.user_api import UserAPI
from config import API_URL


def test_login_with_wrong_password(playwright: Playwright):
    api_context = playwright.request.new_context()
    email, password = UserAPI(api_context).register_user()

    response = api_context.post(
        f"{API_URL}/users/login",
        data= {
            "password": "123",
            "email": email,
        },
    )
    assert response.status == 401,(
        f"Expected 401, got {response.status}: {response.text()}" 
    )

    api_context.dispose()


