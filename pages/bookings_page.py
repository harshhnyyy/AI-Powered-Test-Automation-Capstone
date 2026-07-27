# pages/bookings_page.py
from pages.base_page import BasePage
from playwright.sync_api import Page

class BookingsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    FIRST_NAME = "input[name='firstName']"
    LAST_NAME = "input[name='lastName']"
    AGE = "input[name='age']"
    GENDER = "select[name='gender']"
    PASSPORT = "input[name='passport']"
    EMAIL = "input[name='email']"
    PHONE = "input[name='phone']"
    FF_NUMBER = "input[name='frequentFlyer']"
    CONTINUE_BUTTON = "button:has-text('Continue')"

    def fill_traveller_details(self, first_name, last_name, age, gender, passport, email, phone, ff_number=""):
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.AGE, str(age))
        self.page.select_option(self.GENDER, gender)
        self.fill(self.PASSPORT, passport)
        self.fill(self.EMAIL, email)
        self.fill(self.PHONE, phone)
        if ff_number:
            self.fill(self.FF_NUMBER, ff_number)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)