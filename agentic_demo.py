# agentic_demo.py
from playwright.sync_api import sync_playwright
from pages.home_page import HomePage
from pages.search_page import SearchPage
from utils.data_loader import load_csv
import config

def agentic_flight_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=config.SLOW_MO)
        context = browser.new_context()
        page = context.new_page()

        home = HomePage(page)
        home.open()

        data = load_csv('flight_test_data.csv')[0]
        print(f"🔍 Searching {data['Origin']} → {data['Destination']}...")
        home.search_flight(data['Origin'], data['Destination'])

        search = SearchPage(page)
        search.wait_for_results()
        flight = search.get_flight_details(1)
        print(f"✅ Found flight: {flight['airline']} - {flight['price']}")

        page.screenshot(path="screenshots/agentic_result.png")
        print("📸 Screenshot saved at screenshots/agentic_result.png")

        page.wait_for_timeout(3000)
        context.close()
        browser.close()

if __name__ == "__main__":
    agentic_flight_search()