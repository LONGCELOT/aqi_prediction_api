# Raw JSON Input Examples for AQI Prediction API v2.0

## Current Reading Input (Recommended)

**Endpoint:** `POST /predict_from_current/{model_name}`

**Models:** `lstm`, `linear_regression`, `xgboost`, `random_forest`

```json
{
    "CO": 0.6,
    "NO2": 28.5,
    "SO2": 9.2,
    "O3": 42.1,
    "PM25": 22.8,
    "PM10": 38.4,
    "AQI": 72.3
}
```

## Full Historical Data Input (Advanced)

**Endpoint:** `POST /predict_aqi/{model_name}`

```json
{
    "historical_data": [
        {
            "CO": 0.45,
            "NO2": 24.2,
            "SO2": 7.8,
            "O3": 38.5,
            "PM25": 18.3,
            "PM10": 32.1,
            "AQI": 58.2
        },
        {
            "CO": 0.52,
            "NO2": 26.8,
            "SO2": 8.1,
            "O3": 41.2,
            "PM25": 19.7,
            "PM10": 34.5,
            "AQI": 62.1
        }
        // ... repeat for 48 total hours ...
    ],
    "current_timestamp": "2025-08-21T12:00:00Z"
}
```

## Response Format (All Models)

```json
{
    "model_name": "lstm",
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
```

## Key Changes from v1.0

1. **Input Format:** Now requires structured pollutant data instead of simple arrays
2. **Multiple Predictions:** Returns 8h, 12h, and 24h forecasts
3. **Automatic Processing:** Backend handles all feature engineering
4. **Two Endpoints:** Simple current reading vs full historical data

## Internal Processing

- **48 hours** of historical data
- **24 features** per hour (7 pollutants + 10 time features + 7 derived features)
- **Total input size:** 1152 features (48 × 24)
- **LSTM:** Uses 3D tensor (1, 48, 24)
- **Other models:** Use flattened array (1, 1152)
