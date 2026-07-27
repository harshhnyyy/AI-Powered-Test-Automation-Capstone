# utils/report_generator.py
import csv
import os
from datetime import datetime

def save_flight_details(flights, filename="flight_results.csv"):
    """
    Saves a list of flight dictionaries to a CSV file in the 'outputs/' folder.
    flights: list of dicts with keys: airline, flight_no, departure, arrival, duration, price
    """
    os.makedirs('outputs', exist_ok=True)
    filepath = os.path.join('outputs', filename)
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=flights[0].keys() if flights else [])
        writer.writeheader()
        writer.writerows(flights)
    print(f"Flight details saved to {filepath}")