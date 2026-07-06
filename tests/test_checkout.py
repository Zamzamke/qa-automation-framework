from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout_successfully(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    product_page.add_backpack_to_cart()
    product_page.open_cart()

    cart_page.proceed_to_checkout()

    checkout_page.enter_checkout_information("Zamzam", "Rotich", "00100")
    checkout_page.continue_checkout()
    checkout_page.finish_checkout()

    assert checkout_page.get_success_message() == "Thank you for your order!"


def test_checkout_requires_first_name(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    product_page.add_backpack_to_cart()
    product_page.open_cart()

    cart_page.proceed_to_checkout()

    checkout_page.enter_checkout_information("", "Rotich", "00100")
    checkout_page.continue_checkout()

    assert "First Name is required" in checkout_page.get_error_message()