from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from utils.data_reader import load_json_data


users = load_json_data("test_data/users.json")
products = load_json_data("test_data/products.json")


def test_product_is_added_to_cart(page):
    login_page = LoginPage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)

    valid_user = users["valid_user"]
    backpack = products["backpack"]

    login_page.open()
    login_page.login(valid_user["username"], valid_user["password"])

    product_page.add_product_to_cart(backpack["add_to_cart_button"])
    product_page.open_cart()

    assert cart_page.get_cart_item_count() == 1
    assert cart_page.get_item_name() == backpack["name"]