"""Loads the raw house price data from CSV."""

import pandas as pd

# Use a raw string for Windows paths
DATA_PATH = r"C:\Users\Tavonga\Desktop\ML\House prediction\House Price Prediction Dataset.csv"


def load_data(path: str = DATA_PATH) -> pd.DataFrame:
    """Load house price data from a CSV file."""
    data = pd.read_csv(path)
    return data


if __name__ == "__main__":
    df = load_data()
    print(df.head())