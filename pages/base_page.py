from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")

    def wait_for_selector(self, selector: str, timeout: int = 10_000):
        return self.page.wait_for_selector(selector, timeout=timeout)

    def take_screenshot(self, path: str):
        self.page.screenshot(path=path, full_page=True)