"""Builds new features and prepares X (inputs) and y (target)."""

import pandas as pd

TARGET = "Price"


def engineer_features(data: pd.DataFrame):
    """
    Create new features, encode categorical variables,
    and separate features (X) from target (y).
    """

    data = data.copy()

    # -----------------------------
    # Create new features
    # -----------------------------
    data["total_rooms"] = (
        data["Bedrooms"] + data["Bathrooms"]
    )

    data["total_space"] = (
        data["Bedrooms"]
        + data["Area"]
        + data["Floors"]
        + data["Bathrooms"]
    )

    # -----------------------------
    # Convert categorical variables
    # into dummy variables
    # -----------------------------
    categorical_columns = [
        "Location",
        "Condition",
        "Garage"
    ]

    data = pd.get_dummies(
        data,
        columns=categorical_columns,
        drop_first=True,
        dtype=int
    )

    # -----------------------------
    # Remove ID column
    # -----------------------------
    if "Id" in data.columns:
        data = data.drop(columns=["Id"])

    # -----------------------------
    # Separate X and y
    # -----------------------------
    if TARGET not in data.columns:
        raise ValueError(
            f"Target column '{TARGET}' was not found in the dataset."
        )

    X = data.drop(columns=[TARGET])
    y = data[TARGET]

    # -----------------------------
    # Handle missing values
    # -----------------------------
    numeric_columns = X.select_dtypes(
        include=["number"]
    ).columns

    X[numeric_columns] = X[numeric_columns].fillna(
        X[numeric_columns].mean()
    )

    return X, y