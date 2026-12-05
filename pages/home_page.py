import re
from playwright.sync_api import expect
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        available_products = page.locator("a.card").filter(has_not_text="Out of stock")
        self.first_product = available_products.first
        self.second_product = available_products.nth(1)
        self.uzivatelske_menu = page.locator('[data-test="nav-menu"]')

    def select_first_product(self):
        self.first_product.wait_for(state="visible")
        self.first_product.click()
        expect(self.page).to_have_url(re.compile(r"/product/"))

    def select_second_product(self):
        self.second_product.wait_for(state="visible")
        self.second_product.click()
        expect(self.page).to_have_url(re.compile(r"/product/"))

    def product_buying(self):
        self.select_first_product()

    


    