# tests/conftest.py
import pytest
from playwright.sync_api import sync_playwright
import config

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=config.HEADLESS, slow_mo=config.SLOW_MO)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()