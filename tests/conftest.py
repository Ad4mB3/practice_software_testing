import pytest 
from api.user_api import UserAPI
from playwright.sync_api import Playwright, Page
from config import BASE_URL, API_URL 

 
@pytest.fixture  
def logged_in_page(page: Page, playwright: Playwright):
    api_context= playwright.request.new_context()
    login_api = UserAPI(api_context)
    email, password = login_api.register_user()
    token = login_api.token_creation(email, password)
    
    page.goto(BASE_URL)
    page.wait_for_load_state("domcontentloaded")
    page.evaluate(f"window.localStorage.setItem('auth-token', '{token}')")
    page.reload()
    page.wait_for_load_state("domcontentloaded")

    yield page
    api_context.dispose()


   
