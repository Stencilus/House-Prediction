"""Checks how good the trained model is."""

from sklearn.metrics import mean_absolute_error, r2_score


def evaluate_model(model, X_test, y_test):
    """Evaluate the model using MAE and R²."""

    predictions = model.predict(X_test)

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    r2 = r2_score(
        y_test,
        predictions
    )

    print("\n========== MODEL EVALUATION ==========")
    print(f"Mean Absolute Error: {mae:,.2f}")
    print(f"R² Score: {r2:.3f}")

    return mae, r2