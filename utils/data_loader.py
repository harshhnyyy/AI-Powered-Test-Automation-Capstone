# utils/data_loader.py
import pandas as pd
import os

def load_csv(file_name):
    """
    Loads a CSV file from the 'test_data/' folder and returns a list of dictionaries.
    Example: data = load_csv('flight_test_data.csv')
    """
    file_path = os.path.join('test_data', file_name)
    df = pd.read_csv(file_path)
    return df.to_dict('records')

# Quick test (run this file directly to see if it works)
if __name__ == "__main__":
    routes = load_csv('flight_test_data.csv')
    print(routes)