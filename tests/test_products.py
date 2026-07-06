from pages.login_page import LoginPage
from pages.product_page import ProductPage


def test_products_are_displayed_after_login(page, users, products):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    valid_user = users["valid_user"]

    login_page.open()
    login_page.login(valid_user["username"], valid_user["password"])

    assert product_page.is_on_product_page()
    assert product_page.get_product_count() == 6


def test_add_product_to_cart(page, users, products):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    valid_user = users["valid_user"]
    backpack = products["backpack"]

    login_page.open()
    login_page.login(valid_user["username"], valid_user["password"])

    product_page.add_product_to_cart(backpack["add_to_cart_button"])

    assert product_page.get_cart_badge_count() == "1"