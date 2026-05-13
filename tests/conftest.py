import pytest
import allure
import os
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.globalsqa.com/demo-site/draganddrop/"

SCREENSHOT_DIR = os.path.join(
    os.path.dirname(__file__), "..", "reports", "screenshots"
)
os.makedirs(SCREENSHOT_DIR, exist_ok=True)


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context(viewport={"width": 1280, "height": 800})
    page = context.new_page()
    yield page
    page.close()
    context.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name.replace("[", "_").replace("]", "")
            path = os.path.join(SCREENSHOT_DIR, f"{test_name}_{timestamp}.png")
            page.screenshot(path=path, full_page=True)
            with open(path, "rb") as f:
                allure.attach(
                    f.read(),
                    name="failure_screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )