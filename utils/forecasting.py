import joblib
import pandas as pd

# LOAD MODELS
rf_model = joblib.load(
    "models/random_forest.pkl"
)

sarima_model = joblib.load(
    "models/sarima.pkl"
)

scaler = joblib.load(
    "models/scaler.pkl"
)

# RANDOM FOREST PREDICTION
def predict_random_forest(input_data):

    input_scaled = scaler.transform(input_data)

    prediction = rf_model.predict(
        input_scaled
    )

    return prediction[0]

# SARIMA FORECAST
def predict_sarima(steps=30):

    forecast = sarima_model.get_forecast(
        steps=steps
    )

    return forecast.predicted_mean