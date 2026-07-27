# pages/search_page.py
from pages.base_page import BasePage

class SearchPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    FLIGHT_TABLE = "table"
    ROWS = "table tr"

    def wait_for_results(self):
        """Wait for the flight results table to appear."""
        self.page.wait_for_selector(self.FLIGHT_TABLE, timeout=15000)

    def get_flight_details(self, index=1):
        """Index starts at 1 (skip header row)."""
        row = self.page.locator(self.ROWS).nth(index)
        cells = row.locator("td").all_text_contents()
        if len(cells) >= 6:
            return {
                "airline": cells[2].strip(),
                "flight_no": cells[0].strip(),
                "departure": cells[1].strip(),
                "arrival": cells[3].strip(),
                "price": cells[5].strip()
            }
        return None