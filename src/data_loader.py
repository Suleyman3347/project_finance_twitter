# src/data_loader.py
import pandas as pd
import os

def load_data(data_path: str) -> pd.DataFrame:
    """
    Loads the CSV file from the given path and renames columns
    to more convenient names.
    """
    # Check if file exists
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Data file not found at: {data_path}")

    # Read the CSV file
    df = pd.read_csv(data_path)

    # Make column names more convenient
    rename_map = {
        'Date': 'date',
        'Tweet': 'text',
        'Stock Name': 'ticker',
        'Company Name': 'company'
    }

    df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

    print("Data loaded and columns renamed successfully.")
    return df
