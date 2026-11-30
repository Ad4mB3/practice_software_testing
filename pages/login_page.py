from pages.base_page import BasePage
from playwright.sync_api import Page

class Login_Page(BasePage):
    def __init__(self, page ):
        super().__init__(page)
        self.loginbtn = page.locator('[data-test="login-submit"]')


        
