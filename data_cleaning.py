"""Basic checks and cleaning on the raw data."""

import pandas as pd


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Perform basic data quality checks and remove duplicates."""

    data = data.copy()

    print("\n========== FIRST 5 ROWS ==========")
    print(data.head())

    print("\n========== DATA INFORMATION ==========")
    data.info()

    print("\n========== DESCRIPTIVE STATISTICS ==========")
    print(data.describe())

    print("\n========== MISSING VALUES ==========")
    print(data.isnull().sum())

    print("\n========== DUPLICATES ==========")
    print("Duplicate rows:", data.duplicated().sum())

    # Remove exact duplicate rows
    data = data.drop_duplicates().reset_index(drop=True)

    print("\n========== CLEANING COMPLETE ==========")
    print("Rows after removing duplicates:", len(data))

    return data