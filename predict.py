"""Allows the user to enter house details and receive a predicted price."""

import pandas as pd


LOCATIONS = [
    "Downtown",
    "Suburban",
    "Rural"
]

CONDITIONS = [
    "Excellent",
    "Good",
    "Fair"
]

GARAGE_OPTIONS = [
    "Yes",
    "No"
]


def ask_choice(prompt: str, options: list[str]) -> str:
    """Keep asking until the user enters a valid option."""

    options_text = "/".join(options)

    while True:
        value = input(
            f"{prompt} ({options_text}): "
        ).strip()

        for option in options:
            if value.lower() == option.lower():
                return option

        print(
            f"Invalid choice. Please enter one of: "
            f"{options_text}"
        )


def get_user_input() -> pd.DataFrame:
    """Collect house information from the user."""

    print("\n====================================")
    print("      HOUSE PRICE PREDICTION")
    print("====================================")

    while True:
        try:
            area = float(input("Area (sqft): "))
            if area <= 0:
                print("Area must be greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            bedrooms = int(input("Bedrooms: "))
            if bedrooms < 0:
                print("Bedrooms cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number.")

    while True:
        try:
            bathrooms = int(input("Bathrooms: "))
            if bathrooms < 0:
                print("Bathrooms cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number.")

    while True:
        try:
            floors = int(input("Floors: "))
            if floors < 0:
                print("Floors cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number.")

    while True:
        try:
            year_built = int(input("Year built: "))
            if year_built <= 0:
                print("Please enter a valid year.")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number.")

    location = ask_choice(
        "Location",
        LOCATIONS
    )

    condition = ask_choice(
        "Condition",
        CONDITIONS
    )

    garage = ask_choice(
        "Garage",
        GARAGE_OPTIONS
    )

    # Create engineered features
    total_rooms = bedrooms + bathrooms

    total_space = (
        bedrooms
        + area
        + floors
        + bathrooms
    )

    row = {
        "Area": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Floors": floors,
        "YearBuilt": year_built,
        "total_rooms": total_rooms,
        "total_space": total_space,

        # Dummy variables
        f"Location_{location}": 1,
        f"Condition_{condition}": 1,
        f"Garage_{garage}": 1
    }

    return pd.DataFrame([row])


def predict_price(model, model_columns: list[str]) -> float:
    """Collect user input and predict the house price."""

    user_df = get_user_input()

    # Make sure the user's DataFrame has exactly
    # the same columns as the training data.
    user_df = user_df.reindex(
        columns=model_columns,
        fill_value=0
    )

    # Predict
    predicted_price = model.predict(user_df)[0]

    print("\n====================================")
    print(f"Predicted Price: ${predicted_price:,.2f}")
    print("====================================")

    return predicted_price