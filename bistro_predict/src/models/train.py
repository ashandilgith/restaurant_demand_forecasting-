import pandas as pd
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
import joblib

# Import our custom modules (Modular Design!)
# Note: In Codespaces, you might need to adjust python path, 
# but for now we assume running from root.
from src.data.generator import generate_restaurant_data
from src.data.preprocessing import create_features

def train_model():
    # 1. Load and Process Data
    print("Generating and processing data...")
    raw_df = generate_restaurant_data()
    df = create_features(raw_df)
    
    # 2. Split Features (X) and Target (y)
    # We want to predict 'customers'
    features = ['day_of_week', 'is_weekend', 'customers_lag_1', 
                'customers_lag_7', 'rolling_mean_7']
    target = 'customers'
    
    X = df[features]
    y = df[target]
    
    # 3. Time-Based Split
    # CAUTION: In time series, NEVER split randomly (shuffle=False). 
    # You cannot train on next week to predict tomorrow.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )
    
    # 4. Initialize and Train Model
    model = XGBRegressor(n_estimators=100, learning_rate=0.1)
    model.fit(X_train, y_train)
    
    # 5. Evaluate
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    print(f"Model Trained. Mean Absolute Error: {mae:.2f}")
    
    # 6. Save the model
    joblib.dump(model, 'model.joblib')
    print("Model saved to model.joblib")

if __name__ == "__main__":
    train_model()