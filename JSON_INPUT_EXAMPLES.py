"""
Raw JSON Input Examples for AQI Prediction API v2.0

This file shows the exact JSON format required for each endpoint and model.
All models use the same input format but process it differently internally.
"""

# =============================================================================
# 1. SIMPLIFIED CURRENT READING INPUT (Recommended for most users)
# =============================================================================

# Endpoint: POST /predict_from_current/{model_name}
# Where model_name can be: lstm, linear_regression, xgboost, random_forest

CURRENT_READING_JSON = {
    "CO": 0.6,          # Carbon Monoxide level (mg/m³)
    "NO2": 28.5,        # Nitrogen Dioxide level (μg/m³)
    "SO2": 9.2,         # Sulfur Dioxide level (μg/m³)
    "O3": 42.1,         # Ozone level (μg/m³)
    "PM25": 22.8,       # PM2.5 particle level (μg/m³)
    "PM10": 38.4,       # PM10 particle level (μg/m³)
    "AQI": 72.3         # Current Air Quality Index
}

# Example cURL command:
# curl -X POST "http://127.0.0.1:8000/predict_from_current/lstm" \
#      -H "Content-Type: application/json" \
#      -d '{"CO": 0.6, "NO2": 28.5, "SO2": 9.2, "O3": 42.1, "PM25": 22.8, "PM10": 38.4, "AQI": 72.3}'

# =============================================================================
# 2. FULL HISTORICAL DATA INPUT (Advanced users with 48-hour data)
# =============================================================================

# Endpoint: POST /predict_aqi/{model_name}
# Requires exactly 48 hours of historical data

FULL_HISTORICAL_JSON = {
    "historical_data": [
        # Hour 1 (48 hours ago)
        {
            "CO": 0.45,
            "NO2": 24.2,
            "SO2": 7.8,
            "O3": 38.5,
            "PM25": 18.3,
            "PM10": 32.1,
            "AQI": 58.2,
            "timestamp": "2025-08-19T12:00:00Z"  # Optional - auto-generated if not provided
        },
        # Hour 2 (47 hours ago)
        {
            "CO": 0.52,
            "NO2": 26.8,
            "SO2": 8.1,
            "O3": 41.2,
            "PM25": 19.7,
            "PM10": 34.5,
            "AQI": 62.1,
            "timestamp": "2025-08-19T13:00:00Z"
        },
        # ... continue for all 48 hours ...
        # Hour 48 (current hour)
        {
            "CO": 0.6,
            "NO2": 28.5,
            "SO2": 9.2,
            "O3": 42.1,
            "PM25": 22.8,
            "PM10": 38.4,
            "AQI": 72.3,
            "timestamp": "2025-08-21T12:00:00Z"
        }
    ],
    "current_timestamp": "2025-08-21T12:00:00Z"  # Optional - auto-generated if not provided
}

# =============================================================================
# 3. ACTUAL MODEL PROCESSING (Internal - what models receive)
# =============================================================================

# After preprocessing, all models receive the same normalized features:
# - LSTM: Shape (1, 48, 24) - 3D tensor
# - Linear/XGBoost/RandomForest: Shape (1, 1152) - Flattened (48 * 24)

# Each hour gets converted to 24 features:
PROCESSED_FEATURES_PER_HOUR = [
    # Basic pollutants (7 features) - Normalized 0-1
    "CO_norm",           # CO / 3.0
    "NO2_norm",          # NO2 / 100.0  
    "SO2_norm",          # SO2 / 50.0
    "O3_norm",           # O3 / 150.0
    "PM25_norm",         # PM25 / 100.0
    "PM10_norm",         # PM10 / 150.0
    "AQI_norm",          # AQI / 500.0
    
    # Time features (10 features) - Cyclical encoding
    "hour_sin",          # sin(2π * hour / 24)
    "hour_cos",          # cos(2π * hour / 24)
    "dayofweek_sin",     # sin(2π * dayofweek / 7)
    "dayofweek_cos",     # cos(2π * dayofweek / 7)
    "month_sin",         # sin(2π * month / 12)
    "month_cos",         # cos(2π * month / 12)
    "year_norm",         # (year - 2020) / 5
    "is_weekend",        # 1 if weekend, 0 otherwise
    "is_rush",           # 1 if rush hour (7-9 AM, 5-7 PM weekdays), 0 otherwise
    "rush_weekday",      # is_rush * (1 - is_weekend)
    
    # Historical & derived features (7 features)
    "AQI_1h_ago_norm",   # Previous hour AQI / 500.0
    "AQI_24h_ago_norm",  # 24 hours ago AQI / 500.0
    "PM25_24h_ago_norm", # 24 hours ago PM25 / 100.0
    "AQI_avg_24h_norm",  # 24-hour rolling average AQI / 500.0
    "AQI_trend",         # (current_AQI - previous_AQI) / previous_AQI
    "PM_ratio",          # PM25 / PM10
    "traffic_pollution_norm" # (CO * NO2 / 1000) / 50.0
]

# =============================================================================
# 4. RESPONSE FORMAT (Same for all models)
# =============================================================================

RESPONSE_FORMAT = {
    "model_name": "lstm",  # or "linear_regression", "xgboost", "random_forest"
    "predictions": {
        "8_hours": {
            "aqi": 75.2,
            "category": "Moderate"
        },
        "12_hours": {
            "aqi": 78.5,
            "category": "Moderate"
        },
        "24_hours": {
            "aqi": 82.1,
            "category": "Moderate"
        }
    },
    "input_timestamp": "2025-08-21T12:00:00Z",
    "prediction_timestamp": "2025-08-21T12:05:30.123456Z"
}

# AQI Categories:
# 0-50: "Good"
# 51-100: "Moderate"  
# 101-150: "Unhealthy for Sensitive Groups"
# 151-200: "Unhealthy"
# 201-300: "Very Unhealthy"
# 301+: "Hazardous"

# =============================================================================
# 5. PYTHON EXAMPLES
# =============================================================================

import requests
import json
from datetime import datetime, timedelta

# Example 1: Simple current reading prediction
def predict_current_reading():
    url = "http://127.0.0.1:8000/predict_from_current/lstm"
    data = {
        "CO": 0.6,
        "NO2": 28.5,
        "SO2": 9.2,
        "O3": 42.1,
        "PM25": 22.8,
        "PM10": 38.4,
        "AQI": 72.3
    }
    
    response = requests.post(url, json=data)
    return response.json()

# Example 2: Full historical data prediction
def predict_with_historical_data():
    url = "http://127.0.0.1:8000/predict_aqi/random_forest"
    
    # Generate 48 hours of sample data
    current_time = datetime.now()
    historical_data = []
    
    for i in range(48):
        hour_time = current_time - timedelta(hours=47-i)
        hour_data = {
            "CO": 0.5 + (i * 0.002),  # Gradual increase
            "NO2": 25.0 + (i * 0.1),
            "SO2": 8.0 + (i * 0.05),
            "O3": 40.0 + (i * 0.08),
            "PM25": 20.0 + (i * 0.06),
            "PM10": 35.0 + (i * 0.1),
            "AQI": 65.0 + (i * 0.15),
            "timestamp": hour_time.isoformat() + "Z"
        }
        historical_data.append(hour_data)
    
    data = {
        "historical_data": historical_data,
        "current_timestamp": current_time.isoformat() + "Z"
    }
    
    response = requests.post(url, json=data)
    return response.json()

# =============================================================================
# 6. MODEL-SPECIFIC INTERNAL PROCESSING
# =============================================================================

# LSTM Model:
# - Input: (batch_size=1, timesteps=48, features=24)
# - Architecture: Multi-output with 3 heads (8h, 12h, 24h)
# - Returns: 3 separate predictions simultaneously

# Linear Regression Models:
# - Input: (batch_size=1, features=1152) [48*24 flattened]
# - Architecture: 3 separate LinearRegression models
# - Returns: 3 predictions from 3 different models

# XGBoost Models:
# - Input: (batch_size=1, features=1152) [48*24 flattened] 
# - Architecture: 3 separate XGBRegressor models
# - Returns: 3 predictions from 3 different models

# Random Forest Models:
# - Input: (batch_size=1, features=1152) [48*24 flattened]
# - Architecture: 3 separate RandomForestRegressor models  
# - Returns: 3 predictions from 3 different models
