from pages.login_page import LoginPage
from pages.product_page import ProductPage


def test_products_are_displayed_after_login(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert product_page.is_on_product_page()
    assert product_page.get_product_count() == 6


def test_add_product_to_cart(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    product_page.add_backpack_to_cart()

    assert product_page.get_cart_badge_count() == "1"