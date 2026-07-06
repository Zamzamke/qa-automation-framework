from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_reader import load_json_data


users = load_json_data("test_data/users.json")
products = load_json_data("test_data/products.json")
checkout_data = load_json_data("test_data/checkout.json")


def test_complete_checkout_successfully(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    valid_user = users["valid_user"]
    backpack = products["backpack"]
    customer = checkout_data["valid_customer"]

    login_page.open()
    login_page.login(valid_user["username"], valid_user["password"])

    product_page.add_product_to_cart(backpack["add_to_cart_button"])
    product_page.open_cart()

    cart_page.proceed_to_checkout()

    checkout_page.enter_checkout_information(
        customer["first_name"],
        customer["last_name"],
        customer["postal_code"]
    )

    checkout_page.continue_checkout()
    checkout_page.finish_checkout()

    assert checkout_page.get_success_message() == "Thank you for your order!"


def test_checkout_requires_first_name(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    valid_user = users["valid_user"]
    backpack = products["backpack"]
    customer = checkout_data["missing_first_name"]

    login_page.open()
    login_page.login(valid_user["username"], valid_user["password"])

    product_page.add_product_to_cart(backpack["add_to_cart_button"])
    product_page.open_cart()

    cart_page.proceed_to_checkout()

    checkout_page.enter_checkout_information(
        customer["first_name"],
        customer["last_name"],
        customer["postal_code"]
    )

    checkout_page.continue_checkout()

    assert "First Name is required" in checkout_page.get_error_message()