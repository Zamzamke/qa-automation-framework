from pages.login_page import LoginPage


def test_valid_login(page, users):
    login_page = LoginPage(page)
    valid_user = users["valid_user"]

    login_page.open()
    login_page.login(valid_user["username"], valid_user["password"])

    assert "inventory" in page.url


def test_invalid_login(page, users):
    login_page = LoginPage(page)
    invalid_user = users["invalid_user"]

    login_page.open()
    login_page.login(invalid_user["username"], invalid_user["password"])

    assert "Username and password do not match" in login_page.get_error_message()


def test_locked_out_user_cannot_login(page, users):
    login_page = LoginPage(page)
    locked_user = users["locked_out_user"]

    login_page.open()
    login_page.login(locked_user["username"], locked_user["password"])

    assert "Sorry, this user has been locked out" in login_page.get_error_message()