from playwright.sync_api import Playwright
import pytest 
import time 
from config import BASE_URL, API_URL 

class UserAPI:
    def __init__(self, api_context):
        self.api = api_context
        self.base_url = API_URL

    def token_creation(self, email, password):
        api_response = self.api.post(
            f"{self.base_url}/users/login",
            headers={
                "Accept": "application/json"
            },

            data={
                "email": email,
                "password": password,
            },
    )
        assert api_response.status == 200,(
            f"Api failed to get a token {api_response.json()}"
        )
        Token = api_response.json()["access_token"]
        print (f"Here is your token {Token}")

        return Token 

    def get_invoices(self, token: str):
        api_response = self.api.get(
            f"{self.base_url}/invoices",
            headers={
                "Authorization": f"Bearer {token}",
            } 
        )
        assert api_response.status == 200
        return api_response.json()["data"]

    def notworking_api(self, token):
        api_response = self.api.get(
            f"{self.base_url}/invoices",
            headers={
                "Authorization": f"Bearer {token}"
            },
        )
        return api_response.status 

    def register_user(self):
        password = "Playwright_Qa2026#"

        for _ in range(3):
            email = f"adam{int(time.time() * 1000)}@test.com"
            api_response = self.api.post(
                f"{self.base_url}/users/register",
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
                    "password": password,
                    "email": email,
                },
            )
            if api_response.status == 201:
                return email, password
            time.sleep(2)

        assert api_response.status == 201, (
            f"Registrace selhala ({api_response.status}): {api_response.text()}"
        )