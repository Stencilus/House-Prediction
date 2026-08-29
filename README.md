# 🏠 House Price Prediction

A machine learning project that predicts house prices based on property characteristics such as area, bedrooms, bathrooms, floors, year built, location, condition, and garage availability.

The project demonstrates a complete **machine learning pipeline**, from loading and cleaning data to feature engineering, model training, evaluation, and making predictions on new houses.

---

## 📌 Project Overview

The goal of this project is to build a regression model capable of predicting the price of a house based on its available features.

The pipeline follows this process:

```text
Raw CSV Dataset
       ↓
Data Loading
       ↓
Data Cleaning
       ↓
Feature Engineering
       ↓
Train/Test Split
       ↓
Model Training
       ↓
Model Evaluation
       ↓
Model Saving
       ↓
New House Input
       ↓
Price Prediction
```

---

## 📂 Project Structure

```text
House Price Prediction/
│
├── House Price Prediction Dataset.csv
│
├── generate_data.py
├── data_cleaning.py
├── feature_engineering.py
├── model.py
├── evaluation.py
├── predict.py
├── main.py
│
├── house_price_model.joblib
├── model_columns.joblib
│
└── README.md
```

### File Description

| File                       | Purpose                                                                          |
| -------------------------- | -------------------------------------------------------------------------------- |
| `generate_data.py`         | Loads the raw CSV dataset                                                        |
| `data_cleaning.py`         | Performs basic data quality checks and removes duplicates                        |
| `feature_engineering.py`   | Creates new features and converts categorical variables into numerical variables |
| `model.py`                 | Splits the dataset and trains the machine learning model                         |
| `evaluation.py`            | Evaluates the model using MAE and R²                                             |
| `predict.py`               | Collects new house information and generates predictions                         |
| `main.py`                  | Runs the complete machine learning pipeline                                      |
| `house_price_model.joblib` | Saved trained machine learning model                                             |
| `model_columns.joblib`     | Stores the feature columns expected by the model                                 |
| `README.md`                | Project documentation                                                            |

---

## 📊 Dataset

The dataset contains information about houses and their corresponding prices.

The main features include:

* `Area` — Size of the house in square feet
* `Bedrooms` — Number of bedrooms
* `Bathrooms` — Number of bathrooms
* `Floors` — Number of floors
* `YearBuilt` — Year the house was built
* `Location` — Location category
* `Condition` — Condition of the property
* `Garage` — Whether the property has a garage
* `Price` — Target variable representing the house price
* `Id` — Unique identifier for the property

---

## ⚙️ Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-learn
* Joblib

### Machine Learning

The current project uses:

**Linear Regression**

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
```

---

## 🧹 Data Cleaning

The cleaning stage performs basic data-quality checks, including:

* Viewing the first few records
* Checking dataset information
* Generating descriptive statistics
* Checking for missing values
* Checking for duplicate rows
* Removing duplicate records

Example:

```python
data = data.drop_duplicates()
```

---

## 🛠️ Feature Engineering

Additional features are created to provide the model with more information.

For example:

```python
data["total_rooms"] = (
    data["Bedrooms"] + data["Bathrooms"]
)
```

Categorical variables are converted into numerical variables using one-hot encoding:

```python
data = pd.get_dummies(
    data,
    columns=["Location", "Condition", "Garage"],
    drop_first=True,
    dtype=int
)
```

The `Id` column is removed because it is an identifier rather than a meaningful predictor:

```python
data = data.drop(columns=["Id"])
```

---

## 📚 Train/Test Split

The dataset is divided into training and testing data.

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

### `test_size=0.2`

20% of the dataset is reserved for testing.

```text
80% → Training
20% → Testing
```

### `random_state=42`

Ensures that the same random split is produced each time the program runs.

---

## 🤖 Model Training

The project currently uses a Linear Regression model.

```python
model = LinearRegression()

model.fit(
    X_train,
    y_train
)
```

The model learns relationships between the house features and the target variable, `Price`.

---

## 📈 Model Evaluation

The model is evaluated using two metrics:

### Mean Absolute Error (MAE)

MAE measures the average absolute difference between the predicted and actual house prices.

```python
mae = mean_absolute_error(
    y_test,
    predictions
)
```

For example:

```text
MAE = $20,000
```

means the model's predictions are off by approximately $20,000 on average.

### R² Score

R² measures how much of the variation in house prices is explained by the model.

```python
r2 = r2_score(
    y_test,
    predictions
)
```

General interpretation:

```text
R² = 1.00  → Perfect
R² = 0.80  → Strong
R² = 0.50  → Moderate
R² = 0.00  → No improvement over the mean baseline
R² < 0.00  → Worse than the mean baseline
```

> **Note:** A negative R² does not mean the code failed. It means the current model is performing poorly on the test data and requires further investigation or improvement.

---

## 💾 Saving the Model

After training, the model is saved using Joblib.

```python
joblib.dump(
    model,
    "house_price_model.joblib"
)
```

The feature structure is also saved:

```python
joblib.dump(
    list(X.columns),
    "model_columns.joblib"
)
```

This allows the trained model to be reused without retraining it every time.

---

## 🔮 Making Predictions

The user can enter information about a house through the command line.

Example:

```text
Area (sqft): 1500
Bedrooms: 3
Bathrooms: 2
Floors: 2
Year built: 2015
Location: Suburban
Condition: Good
Garage: Yes
```

The system then produces:

```text
Predicted Price: $XXX,XXX.XX
```

---

## 🚀 Installation

Clone or download the project and navigate into the project directory.

Install the required Python packages:

```bash
pip install pandas scikit-learn joblib
```

---

## ▶️ Running the Project

Make sure the dataset path in `generate_data.py` points to the location of your CSV file.

Example:

```python
DATA_PATH = r"C:\Users\Tavonga\Desktop\ML\House prediction\House Price Prediction Dataset.csv"
```

Then run:

```bash
python main.py
```

The program will automatically:

1. Load the dataset
2. Clean the data
3. Engineer features
4. Split the dataset
5. Train the model
6. Evaluate the model
7. Save the trained model
8. Ask for new house information
9. Predict the house price

---

## 🧪 Example Output

```text
====================================
STEP 1: LOADING DATA
====================================
Dataset shape: (XXXX, XX)

====================================
STEP 2: CLEANING DATA
====================================

========== MISSING VALUES ==========
...

========== DUPLICATES ==========
Duplicate rows: X

====================================
STEP 3: FEATURE ENGINEERING
====================================

Number of features: XX

====================================
STEP 4: TRAINING MODEL
====================================
Model training completed.

====================================
STEP 5: EVALUATING MODEL
====================================

Mean Absolute Error: XX,XXX.XX
R² Score: X.XXX

====================================
STEP 6: SAVING MODEL
====================================
Model saved as: house_price_model.joblib

====================================
STEP 7: MAKE A PREDICTION
====================================

Area (sqft): 1500
Bedrooms: 3
Bathrooms: 2
Floors: 2
Year built: 2015
Location (Downtown/Suburban/Rural): Suburban
Condition (Excellent/Good/Fair): Good
Garage (Yes/No): Yes

Predicted Price: $XXX,XXX.XX
```

---

## 🔄 Future Improvements

The current implementation provides a basic end-to-end regression pipeline. Future improvements could include:

* Better feature engineering
* Exploratory Data Analysis (EDA)
* Feature selection
* Feature scaling where appropriate
* Cross-validation
* Hyperparameter tuning
* Random Forest Regression
* Gradient Boosting
* XGBoost
* Model comparison
* Outlier detection
* Improved missing-value treatment
* Visualization of model performance
* Saving preprocessing steps together with the model
* Building a web interface using Streamlit
* Deploying the prediction API
* Containerizing the application with Docker

---

## 🎯 Learning Objectives

This project demonstrates practical concepts in:

* Data loading
* Data cleaning
* Exploratory data inspection
* Feature engineering
* Categorical encoding
* Train/test splitting
* Regression
* Model training
* Model evaluation
* Model persistence
* Prediction/inference
* Basic ML project organization

---

## 👨‍💻 Author

**Tavonga Dube**

Artificial Intelligence Student
Africa University

---

## 📄 License

This project is intended for educational and learning purposes.
