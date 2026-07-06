from pages.login_page import LoginPage
from pages.menu_page import MenuPage
from config.settings import BASE_URL


def test_logout_successfully(page, users):
    login_page = LoginPage(page)
    menu_page = MenuPage(page)

    valid_user = users["valid_user"]

    login_page.open()
    login_page.login(
        valid_user["username"],
        valid_user["password"]
    )

    menu_page.logout()

    assert page.url == BASE_URL