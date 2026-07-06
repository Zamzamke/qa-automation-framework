from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_product_is_added_to_cart(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    product_page.add_backpack_to_cart()
    product_page.open_cart()

    assert cart_page.get_cart_item_count() == 1
    assert cart_page.get_item_name() == "Sauce Labs Backpack"