import os
import pytest
from playwright.sync_api import sync_playwright
from utils.data_reader import load_json_data

@pytest.fixture
def page(request):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        yield page

        if request.node.rep_call.failed:
            os.makedirs("screenshots", exist_ok=True)
            screenshot_path = f"screenshots/{request.node.name}.png"
            page.screenshot(path=screenshot_path, full_page=True)

        browser.close()

@pytest.fixture
def users():
    return load_json_data("test_data/users.json")

@pytest.fixture
def products():
    return load_json_data("test_data/products.json")

@pytest.fixture
def checkout_data():
    return load_json_data("test_data/checkout.json")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)