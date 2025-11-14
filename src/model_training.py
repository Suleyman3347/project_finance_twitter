# src/model_training.py
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import pandas as pd

def train_and_evaluate_model(df: pd.DataFrame):
    """
    Train a Random Forest Regressor on the dataset and print the R2 score.
    """
    features = ['polarity', 'tweet_length']
    target = 'Close'  # The closing price column in Yahoo Finance data is usually 'Close'. Check to be sure!

    # Check if the target column exists
    if target not in df.columns:
        print(f"Warning: Target column '{target}' not found. Skipping model training.")
        return

    # Use only rows where the target and feature columns are not NaN
    df_model = df.dropna(subset=[target] + features)

    X = df_model[features]
    y = df_model[target]

    # Prevent training with too few samples
    if len(X) < 10:
        print("Not enough data to train the model.")
        return

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train Random Forest
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)

    # Predictions
    y_pred_rf = rf_model.predict(X_test)

    # Model performance
    score = r2_score(y_test, y_pred_rf)
    print(f"Random Forest R2 Score: {score}")
