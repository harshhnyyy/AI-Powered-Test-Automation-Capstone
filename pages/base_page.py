# pages/base_page.py
from playwright.sync_api import Page
import config

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = config.TIMEOUT

    def navigate(self, url):
        self.page.goto(url, timeout=self.timeout)

    def click(self, locator):
        self.page.locator(locator).click(timeout=self.timeout)

    def fill(self, locator, text):
        self.page.locator(locator).fill(text, timeout=self.timeout)

    def get_text(self, locator):
        return self.page.locator(locator).text_content(timeout=self.timeout)

    def wait_for_selector(self, locator):
        self.page.wait_for_selector(locator, timeout=self.timeout)

    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()

    def take_screenshot(self, name):
        self.page.screenshot(path=f"screenshots/{name}.png")