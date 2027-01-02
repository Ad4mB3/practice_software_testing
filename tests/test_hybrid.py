import re

from playwright.sync_api import Page, Playwright, expect

from api.user_api import UserAPI
from config import BASE_URL
from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage
from pages.product_page import ProductPage


def test_skip_login(logged_in_page: Page):
    # The fixture signs the user in with an API token
    home_page = HomePage(logged_in_page)
    expect(home_page.user_menu).to_contain_text("Adam Tester")


def test_adding_item_to_cart(logged_in_page: Page):
    HomePage(logged_in_page).select_first_product()
    ProductPage(logged_in_page).adding_to_cart()

    expect(logged_in_page).to_have_url(re.compile(".*checkout.*"))
    expect(CheckoutPage(logged_in_page).quantity).to_have_value("1")


def test_flow_signin_signout(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    home_page.signout()

    expect(home_page.signout_check()).to_be_visible()
    assert logged_in_page.evaluate("window.localStorage.getItem('auth-token')") is None


def test_complete_checkout_flow(logged_in_page: Page):
    HomePage(logged_in_page).select_first_product()
    ProductPage(logged_in_page).adding_to_cart()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.buy_with_cash()

    expect(checkout_page.order_confirmation).to_contain_text("Thanks for your order!")


def test_cart_logic(logged_in_page: Page):
    home_page = HomePage(logged_in_page)
    product_page = ProductPage(logged_in_page)
    checkout_page = CheckoutPage(logged_in_page)

    # Add two items to the cart
    home_page.select_first_product()
    product_page.adding_to_cart()
    home_page.go_home()
    home_page.select_second_product()
    product_page.adding_to_cart()
    home_page.go_cart()

    # Remove one item and change the quantity of the other
    checkout_page.first_item_delete()
    checkout_page.set_quantity("2")
    expect(checkout_page.quantity).to_have_value("2")

    checkout_page.buy_with_cash()


def test_api_payment_confirmation(logged_in_page: Page):
    HomePage(logged_in_page).select_first_product()
    ProductPage(logged_in_page).adding_to_cart()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.buy_with_cash()

    invoice_number = checkout_page.get_invoice_number()
    token = logged_in_page.evaluate("localStorage.getItem('auth-token')")
    invoices = UserAPI(logged_in_page.request).get_invoices(token)

    assert invoice_number in [invoice["invoice_number"] for invoice in invoices]


def test_guest_redirected_from_invoices(page: Page):
    page.goto(f"{BASE_URL}/account/invoices")
    expect(page).to_have_url(re.compile(r".*/auth/login"), timeout=30000)


def test_unauthorized_api_access(playwright: Playwright):
    api_context = playwright.request.new_context()
    status = UserAPI(api_context).get_invoices_status(token="1010")

    assert status == 401, f"Expected 401, got {status}"
    api_context.dispose()


def test_search_logic(page: Page):
    page.goto(BASE_URL)
    home_page = HomePage(page)
    home_page.searching_product("pliers")

    expect(home_page.search_done).to_be_visible()
    expect(home_page.product_names.first).to_be_visible()

    for name in home_page.product_names.all_inner_texts():
        assert "pliers" in name.lower(), f"Unexpected product: {name}"


def test_search_no_results(page: Page):
    page.goto(BASE_URL)
    home_page = HomePage(page)
    home_page.searching_product("xyzabc123")

    expect(home_page.no_results).to_be_visible()
    expect(home_page.product_names).to_have_count(0)
