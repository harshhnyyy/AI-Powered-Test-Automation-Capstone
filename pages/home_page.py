# pages/home_page.py
from pages.base_page import BasePage
import config

class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    FROM_DROPDOWN = "select[name='fromPort']"
    TO_DROPDOWN = "select[name='toPort']"
    SEARCH_BUTTON = "input[type='submit']"

    def open(self):
        self.navigate(config.BASE_URL)
        self.page.wait_for_selector(self.FROM_DROPDOWN, state="visible", timeout=config.TIMEOUT)

    def search_flight(self, origin, destination):
        # Wait for dropdowns to be ready
        self.page.wait_for_selector(self.FROM_DROPDOWN, state="visible")
        self.page.wait_for_selector(self.TO_DROPDOWN, state="visible")
        
        # Select options
        self.page.select_option(self.FROM_DROPDOWN, origin)
        self.page.select_option(self.TO_DROPDOWN, destination)
        
        # Click search
        self.click(self.SEARCH_BUTTON)