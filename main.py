"""Runs the whole pipeline: load -> clean -> feature engineer -> train -> evaluate -> save."""
 
import joblib
 
from generate_data import load_data
from data_cleaning import clean_data
from feature_engineering import engineer_features
from model import train_model
from evaluation import evaluate_model
from predict import predict_price
 
# 1. Load
data = load_data()
 
# 2. Clean
data = clean_data(data)
 
# 3. Feature engineering
X, y = engineer_features(data)
 
# 4. Train
model, X_test, y_test = train_model(X, y)
 
# 5. Evaluate
evaluate_model(model, X_test, y_test)
 
# 6. Save the model and the column layout it expects
joblib.dump(model, "house_price_model.joblib")
joblib.dump(list(X.columns), "model_columns.joblib")
print("Model saved as house_price_model.joblib")
 
# 7. Let the user try their own house features
while True:
    predict_price(model, list(X.columns))
    again = input("\nPredict another house? (y/n): ").strip().lower()
    if again != "y":
        break