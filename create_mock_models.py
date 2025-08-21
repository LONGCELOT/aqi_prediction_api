"""
Mock Model Generator for AQI Prediction API

This script creates trained models that can predict AQI for 8, 12, and 24 hours ahead
using 48 hours of historical data with the following features:
[CO, NO2, SO2, O3, PM25, PM10, AQI, hour_sin, hour_cos, dayofweek_sin, dayofweek_cos, 
 month_sin, month_cos, year_norm, AQI_1h_ago, AQI_24h_ago, PM25_24h_ago, is_weekend, 
 is_rush, rush_weekday, AQI_avg_24h, AQI_trend, PM_ratio, traffic_pollution]

Usage:
    python create_mock_models.py
"""

import os
import numpy as np
import joblib
import math
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def create_time_features(timestamp):
    """Create cyclical time features from timestamp."""
    hour = timestamp.hour
    dayofweek = timestamp.weekday()
    month = timestamp.month
    year = timestamp.year
    
    # Cyclical encoding
    hour_sin = math.sin(2 * math.pi * hour / 24)
    hour_cos = math.cos(2 * math.pi * hour / 24)
    dayofweek_sin = math.sin(2 * math.pi * dayofweek / 7)
    dayofweek_cos = math.cos(2 * math.pi * dayofweek / 7)
    month_sin = math.sin(2 * math.pi * month / 12)
    month_cos = math.cos(2 * math.pi * month / 12)
    
    # Normalize year (assuming data from 2020-2025)
    year_norm = (year - 2020) / 5
    
    # Weekend indicator
    is_weekend = 1 if dayofweek >= 5 else 0
    
    # Rush hour indicator (7-9 AM, 5-7 PM on weekdays)
    is_rush = 1 if (not is_weekend and ((7 <= hour <= 9) or (17 <= hour <= 19))) else 0
    rush_weekday = is_rush * (1 - is_weekend)
    
    return [hour_sin, hour_cos, dayofweek_sin, dayofweek_cos, month_sin, month_cos, 
            year_norm, is_weekend, is_rush, rush_weekday]

def create_mock_time_series_data(n_sequences=2000, sequence_length=48):
    """
    Create mock training data for AQI prediction with 48-hour sequences.
    
    Args:
        n_sequences (int): Number of training sequences
        sequence_length (int): Length of each sequence (48 hours)
    
    Returns:
        tuple: X (48-hour sequences), y_8h, y_12h, y_24h (target AQI values)
    """
    np.random.seed(42)  # For reproducible results
    
    X_sequences = []
    y_8h, y_12h, y_24h = [], [], []
    
    base_time = datetime(2023, 1, 1)
    
    for seq_idx in range(n_sequences):
        sequence = []
        current_time = base_time + timedelta(hours=seq_idx * 24)  # Start each sequence at different time
        
        # Generate realistic base pollution levels with daily and seasonal patterns
        base_co = 0.5 + 0.3 * math.sin(2 * math.pi * seq_idx / 365)  # Seasonal variation
        base_no2 = 20 + 15 * math.sin(2 * math.pi * seq_idx / 365)
        base_so2 = 5 + 3 * math.sin(2 * math.pi * seq_idx / 365)
        base_o3 = 30 + 20 * math.sin(2 * math.pi * seq_idx / 365)
        base_pm25 = 15 + 10 * math.sin(2 * math.pi * seq_idx / 365)
        base_pm10 = 25 + 15 * math.sin(2 * math.pi * seq_idx / 365)
        
        aqi_history = []
        pm25_history = []
        
        for hour in range(sequence_length + 24):  # Extra 24 hours for future predictions
            timestamp = current_time + timedelta(hours=hour)
            
            # Daily patterns (higher pollution during rush hours)
            daily_factor = 1 + 0.3 * math.sin(2 * math.pi * timestamp.hour / 24)
            
            # Add random variations
            co = max(0, base_co * daily_factor + np.random.normal(0, 0.1))
            no2 = max(0, base_no2 * daily_factor + np.random.normal(0, 5))
            so2 = max(0, base_so2 * daily_factor + np.random.normal(0, 2))
            o3 = max(0, base_o3 * (2 - daily_factor) + np.random.normal(0, 8))  # O3 inverse pattern
            pm25 = max(0, base_pm25 * daily_factor + np.random.normal(0, 5))
            pm10 = max(0, base_pm10 * daily_factor + np.random.normal(0, 8))
            
            # Calculate AQI based on pollutants (simplified)
            aqi = min(500, max(0, pm25 * 4 + pm10 * 2 + no2 * 0.5 + so2 * 2 + o3 * 0.8 + np.random.normal(0, 10)))
            
            aqi_history.append(aqi)
            pm25_history.append(pm25)
            
            if hour < sequence_length:  # Only for the 48-hour input sequence
                # Get time features
                time_features = create_time_features(timestamp)
                
                # Historical features
                aqi_1h_ago = aqi_history[-2] if len(aqi_history) > 1 else aqi
                aqi_24h_ago = aqi_history[-25] if len(aqi_history) > 24 else aqi
                pm25_24h_ago = pm25_history[-25] if len(pm25_history) > 24 else pm25
                
                # Aggregate features
                recent_aqi = aqi_history[-24:] if len(aqi_history) >= 24 else aqi_history
                aqi_avg_24h = np.mean(recent_aqi)
                aqi_trend = (aqi - aqi_1h_ago) / max(aqi_1h_ago, 1)  # Percentage change
                pm_ratio = pm25 / max(pm10, 1)
                traffic_pollution = co * no2 / 1000  # Simplified traffic pollution index
                
                # Normalize values (using the provided normalization as reference)
                co_norm = co / 3.0  # Normalize to 0-1 range
                no2_norm = no2 / 100.0
                so2_norm = so2 / 50.0
                o3_norm = o3 / 150.0
                pm25_norm = pm25 / 100.0
                pm10_norm = pm10 / 150.0
                aqi_norm = aqi / 500.0
                
                # Create feature vector for this hour
                hour_features = [
                    co_norm, no2_norm, so2_norm, o3_norm, pm25_norm, pm10_norm, aqi_norm
                ] + time_features + [
                    aqi_1h_ago / 500.0, aqi_24h_ago / 500.0, pm25_24h_ago / 100.0,
                    aqi_avg_24h / 500.0, aqi_trend, pm_ratio, traffic_pollution / 50.0
                ]
                
                sequence.append(hour_features)
        
        if len(sequence) == sequence_length:
            X_sequences.append(sequence)
            
            # Target values (future AQI predictions)
            y_8h.append(aqi_history[sequence_length + 7])  # 8 hours ahead
            y_12h.append(aqi_history[sequence_length + 11])  # 12 hours ahead
            y_24h.append(aqi_history[sequence_length + 23])  # 24 hours ahead
    
    return np.array(X_sequences), np.array(y_8h), np.array(y_12h), np.array(y_24h)

def create_linear_regression_model():
    """Create and save Linear Regression models for 8h, 12h, and 24h predictions."""
    print("Creating Linear Regression models...")
    
    X_sequences, y_8h, y_12h, y_24h = create_mock_time_series_data()
    
    # Flatten sequences for linear models (48 timesteps * 24 features = 1152 features)
    X_flat = X_sequences.reshape(X_sequences.shape[0], -1)
    
    # Create separate models for each prediction horizon
    models = {}
    for horizon, y_target in [('8h', y_8h), ('12h', y_12h), ('24h', y_24h)]:
        X_train, X_test, y_train, y_test = train_test_split(X_flat, y_target, test_size=0.2, random_state=42)
        
        model = LinearRegression()
        model.fit(X_train, y_train)
        
        # Calculate training score
        score = model.score(X_test, y_test)
        print(f"Linear Regression {horizon} R² Score: {score:.3f}")
        
        models[horizon] = model
    
    # Save models
    os.makedirs("models", exist_ok=True)
    joblib.dump(models, "models/linear_reg_model.joblib")
    print("✅ Linear Regression models saved to models/linear_reg_model.joblib")

def create_random_forest_model():
    """Create and save Random Forest models for 8h, 12h, and 24h predictions."""
    print("Creating Random Forest models...")
    
    X_sequences, y_8h, y_12h, y_24h = create_mock_time_series_data()
    
    # Flatten sequences for tree-based models
    X_flat = X_sequences.reshape(X_sequences.shape[0], -1)
    
    # Create separate models for each prediction horizon
    models = {}
    for horizon, y_target in [('8h', y_8h), ('12h', y_12h), ('24h', y_24h)]:
        X_train, X_test, y_train, y_test = train_test_split(X_flat, y_target, test_size=0.2, random_state=42)
        
        model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
        model.fit(X_train, y_train)
        
        # Calculate training score
        score = model.score(X_test, y_test)
        print(f"Random Forest {horizon} R² Score: {score:.3f}")
        
        models[horizon] = model
    
    # Save models
    joblib.dump(models, "models/random_forest_model.joblib")
    print("✅ Random Forest models saved to models/random_forest_model.joblib")

def create_xgboost_model():
    """Create and save XGBoost models for 8h, 12h, and 24h predictions."""
    try:
        import xgboost as xgb
        print("Creating XGBoost models...")
        
        X_sequences, y_8h, y_12h, y_24h = create_mock_time_series_data()
        
        # Flatten sequences for XGBoost
        X_flat = X_sequences.reshape(X_sequences.shape[0], -1)
        
        # Create separate models for each prediction horizon
        models = {}
        for horizon, y_target in [('8h', y_8h), ('12h', y_12h), ('24h', y_24h)]:
            X_train, X_test, y_train, y_test = train_test_split(X_flat, y_target, test_size=0.2, random_state=42)
            
            model = xgb.XGBRegressor(n_estimators=100, random_state=42, verbosity=0)
            model.fit(X_train, y_train)
            
            # Calculate training score
            score = model.score(X_test, y_test)
            print(f"XGBoost {horizon} R² Score: {score:.3f}")
            
            models[horizon] = model
        
        # Save models
        joblib.dump(models, "models/xgboost_model.joblib")
        print("✅ XGBoost models saved to models/xgboost_model.joblib")
        
    except ImportError:
        print("⚠️ XGBoost not installed. Skipping XGBoost model creation.")
        print("Install with: pip install xgboost")

def create_lstm_model():
    """Create and save LSTM models for 8h, 12h, and 24h predictions."""
    try:
        import tensorflow as tf
        from tensorflow.keras.models import Sequential, Model
        from tensorflow.keras.layers import LSTM, Dense, Dropout, Input
        
        print("Creating LSTM models...")
        
        X_sequences, y_8h, y_12h, y_24h = create_mock_time_series_data()
        
        # Split data
        split_idx = int(0.8 * len(X_sequences))
        X_train, X_test = X_sequences[:split_idx], X_sequences[split_idx:]
        
        # Create a multi-output LSTM model
        input_layer = Input(shape=(48, 24))  # 48 timesteps, 24 features
        
        # Shared LSTM layers
        lstm1 = LSTM(64, return_sequences=True)(input_layer)
        dropout1 = Dropout(0.2)(lstm1)
        lstm2 = LSTM(32, return_sequences=False)(dropout1)
        dropout2 = Dropout(0.2)(lstm2)
        
        # Separate output heads for each prediction horizon
        dense_shared = Dense(16, activation='relu')(dropout2)
        
        output_8h = Dense(1, name='aqi_8h')(dense_shared)
        output_12h = Dense(1, name='aqi_12h')(dense_shared)
        output_24h = Dense(1, name='aqi_24h')(dense_shared)
        
        model = Model(inputs=input_layer, outputs=[output_8h, output_12h, output_24h])
        
        model.compile(
            optimizer='adam',
            loss={'aqi_8h': 'mse', 'aqi_12h': 'mse', 'aqi_24h': 'mse'},
            metrics={'aqi_8h': 'mae', 'aqi_12h': 'mae', 'aqi_24h': 'mae'}
        )
        
        # Prepare training data
        y_train_dict = {
            'aqi_8h': y_8h[:split_idx],
            'aqi_12h': y_12h[:split_idx],
            'aqi_24h': y_24h[:split_idx]
        }
        
        y_test_dict = {
            'aqi_8h': y_8h[split_idx:],
            'aqi_12h': y_12h[split_idx:],
            'aqi_24h': y_24h[split_idx:]
        }
        
        # Train model
        history = model.fit(
            X_train, y_train_dict,
            epochs=50, batch_size=32,
            validation_data=(X_test, y_test_dict),
            verbose=0
        )
        
        # Save model
        model.save("models/lstm_model.keras")
        print("✅ LSTM model saved to models/lstm_model.keras")
        
        # Print final validation losses
        val_losses = {k: v[-1] for k, v in history.history.items() if k.startswith('val_')}
        print(f"Final validation losses: {val_losses}")
        
    except ImportError:
        print("⚠️ TensorFlow not installed. Skipping LSTM model creation.")
        print("Install with: pip install tensorflow")

def main():
    """Create all mock models for multi-horizon AQI prediction."""
    print("🚀 Creating mock models for AQI Prediction API...")
    print("Features: 48-hour historical data with 24 features per hour")
    print("Predictions: 8h, 12h, and 24h ahead")
    print("=" * 60)
    
    # Create models directory
    os.makedirs("models", exist_ok=True)
    
    # Create all models
    create_linear_regression_model()
    print()
    
    create_random_forest_model()
    print()
    
    create_xgboost_model()
    print()
    
    create_lstm_model()
    print()
    
    print("=" * 60)
    print("🎉 Mock model creation complete!")
    print("\nModels created:")
    print("- Linear Regression: 3 models (8h, 12h, 24h)")
    print("- Random Forest: 3 models (8h, 12h, 24h)")
    print("- XGBoost: 3 models (8h, 12h, 24h)")
    print("- LSTM: 1 multi-output model (8h, 12h, 24h)")
    print("\nInput format: 48 hours × 24 features")
    print("Features per hour: [CO, NO2, SO2, O3, PM25, PM10, AQI, hour_sin, hour_cos,")
    print("                   dayofweek_sin, dayofweek_cos, month_sin, month_cos, year_norm,")
    print("                   AQI_1h_ago, AQI_24h_ago, PM25_24h_ago, is_weekend, is_rush,")
    print("                   rush_weekday, AQI_avg_24h, AQI_trend, PM_ratio, traffic_pollution]")
    print("\nYou can now run the FastAPI application:")
    print("python main.py")
    print("\nOr install dependencies first:")
    print("pip install -r requirements.txt")

if __name__ == "__main__":
    main()
