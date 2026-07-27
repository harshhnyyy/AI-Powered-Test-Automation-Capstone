# utils/helpers.py
import random
import string
from datetime import datetime

def generate_unique_email():
    """Generates a random email for testing to avoid duplicates."""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"test_{random_str}@example.com"

def format_date(date_str):
    """
    Converts a date string like '2026-08-10' to the format MakeMyTrip expects.
    Returns: 'Aug 10, 2026'
    """
    dt = datetime.strptime(date_str, '%Y-%m-%d')
    return dt.strftime('%b %d, %Y')

def extract_numbers(text):
    """Extract all digits from a string and return as integer (handles ₹ and commas)."""
    import re
    numbers = re.findall(r'\d+', text.replace(',', ''))
    return int(''.join(numbers)) if numbers else 0

def wait_for(seconds):
    """Simple sleep (use sparingly; prefer Playwright's wait methods)."""
    import time
    time.sleep(seconds)