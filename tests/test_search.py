# tests/test_search.py
import pytest
from pages.home_page import HomePage
from pages.search_page import SearchPage
from utils.data_loader import load_csv
from utils.report_generator import save_flight_details

@pytest.mark.smoke
def test_flight_search(page):
    """Search for a flight on BlazeDemo and verify results."""
    home = HomePage(page)
    home.open()

    data = load_csv('flight_test_data.csv')[0]
    home.search_flight(data['Origin'], data['Destination'])

    search = SearchPage(page)
    search.wait_for_results()

    flight = search.get_flight_details(1)  # first row after header
    assert flight is not None, "No flight data found"
    assert flight["airline"] is not None, "Airline name missing"
    print(f"✅ Flight found: {flight['airline']} - {flight['price']}")

    save_flight_details([flight], "flight_results.csv")
    home.take_screenshot("blaze_search_result")

@pytest.mark.skip(reason="BlazeDemo has limited city pairs, skip negative test")
def test_skip_negative():
    """Placeholder – skipped because BlazeDemo's dropdown doesn't support invalid cities."""
    pass
