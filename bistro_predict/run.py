import streamlit as st
import pandas as pd
import joblib
import numpy as np
from src.data.preprocessing import create_features

# Page Config
st.set_page_config(page_title="BistroPredict", layout="wide")

st.title("🍽️ BistroPredict: Restaurant Forecast")

# 1. Load Model
@st.cache_resource
def load_model():
    return joblib.load('model.joblib')

try:
    model = load_model()
except:
    st.error("Model not found. Please run training script first.")
    st.stop()

# 2. User Input Section
st.sidebar.header("Input Parameters")
# We allow user to input "Yesterday's" data to predict "Today"
yesterday_customers = st.sidebar.number_input("Customers Yesterday", value=50)
last_week_customers = st.sidebar.number_input("Customers Same Day Last Week", value=55)
rolling_avg = st.sidebar.number_input("Average Last 7 Days", value=52)
date_input = st.sidebar.date_input("Date to Predict")

# 3. Preprocess Input
# We must format the user input EXACTLY how the model saw it during training
day_of_week = date_input.weekday()
is_weekend = 1 if day_of_week >= 4 else 0

input_data = pd.DataFrame({
    'day_of_week': [day_of_week],
    'is_weekend': [is_weekend],
    'customers_lag_1': [yesterday_customers],
    'customers_lag_7': [last_week_customers],
    'rolling_mean_7': [rolling_avg]
})

# 4. Predict
if st.button("Generate Forecast"):
    prediction = model.predict(input_data)[0]
    
    st.success(f"Predicted Customers: {int(prediction)}")
    
    # Visual Metric
    st.metric(label="Expected Footfall", value=int(prediction), 
              delta=int(prediction - yesterday_customers))