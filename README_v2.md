# AQI Prediction API v2.0

## Overview

This FastAPI application provides **multi-horizon Air Quality Index (AQI) predictions** using machine learning models. The API predicts AQI values for **8 hours**, **12 hours**, and **24 hours** ahead using **48 hours of historical data** with comprehensive features.

## ✨ New Features in v2.0

- **Multi-horizon predictions**: Get forecasts for 8h, 12h, and 24h ahead in a single request
- **48-hour historical data input**: Uses comprehensive time-series data for better accuracy
- **24 features per hour**: Includes pollutants, time features, and derived metrics
- **Automatic timestamp tracking**: Backend handles time features automatically
- **Simplified current reading endpoint**: Just provide current readings, API builds history
- **Enhanced feature engineering**: Includes cyclical time encoding and pollution trends

## 🏗️ Architecture

### Input Data Structure

The API expects **48 hours** of historical data, with **24 features** per hour:

#### Core Pollutant Features (7):
- `CO`: Carbon Monoxide level
- `NO2`: Nitrogen Dioxide level  
- `SO2`: Sulfur Dioxide level
- `O3`: Ozone level
- `PM25`: PM2.5 particle level
- `PM10`: PM10 particle level
- `AQI`: Air Quality Index

#### Time Features (10):
- `hour_sin`, `hour_cos`: Cyclical hour encoding (0-23)
- `dayofweek_sin`, `dayofweek_cos`: Cyclical day of week encoding
- `month_sin`, `month_cos`: Cyclical month encoding  
- `year_norm`: Normalized year
- `is_weekend`: Weekend indicator (0/1)
- `is_rush`: Rush hour indicator (0/1)
- `rush_weekday`: Rush hour on weekday (0/1)

#### Historical & Derived Features (7):
- `AQI_1h_ago`: AQI value 1 hour ago
- `AQI_24h_ago`: AQI value 24 hours ago
- `PM25_24h_ago`: PM2.5 value 24 hours ago
- `AQI_avg_24h`: 24-hour rolling average AQI
- `AQI_trend`: AQI trend (percentage change)
- `PM_ratio`: PM2.5/PM10 ratio
- `traffic_pollution`: Traffic pollution index (CO × NO2)

### Model Types

1. **LSTM Neural Network**: Multi-output model with shared layers
2. **Linear Regression**: Ensemble of 3 models (8h, 12h, 24h)
3. **Random Forest**: Ensemble of 3 models (8h, 12h, 24h) 
4. **XGBoost**: Ensemble of 3 models (8h, 12h, 24h)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create Mock Models

```bash
python create_mock_models.py
```

This creates trained models with realistic data patterns including:
- Daily pollution cycles (higher during rush hours)
- Seasonal variations
- Weekend vs weekday patterns
- Meteorological influences

### 3. Start the API

```bash
python main.py
```

The API will be available at `http://127.0.0.1:8000`

### 4. Test the API

```bash
python test_new_api.py
```

## 📡 API Endpoints

### 1. Current Reading Prediction (Recommended)

**POST** `/predict_from_current/{model_name}`

Simplified endpoint that takes current readings and automatically builds 48-hour history.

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

### 2. Full Historical Data Prediction

**POST** `/predict_aqi/{model_name}`

Full endpoint that accepts complete 48-hour historical data.

```json
{
  "historical_data": [
    {
      "CO": 0.5,
      "NO2": 25.0,
      "SO2": 8.0,
      "O3": 45.0,
      "PM25": 20.0,
      "PM10": 35.0,
      "AQI": 65.0,
      "timestamp": "2025-08-20T12:00:00Z"
    }
    // ... 47 more hours
  ],
  "current_timestamp": "2025-08-21T12:00:00Z"
}
```

### Response Format

Both endpoints return the same format:

```json
{
  "model_name": "lstm",
  "predictions": {
    "8_hours": {
      "aqi": 68.5,
      "category": "Moderate"
    },
    "12_hours": {
      "aqi": 72.1,
      "category": "Moderate"
    },
    "24_hours": {
      "aqi": 78.3,
      "category": "Moderate"
    }
  },
  "input_timestamp": "2025-08-21T12:00:00Z",
  "prediction_timestamp": "2025-08-21T12:05:00Z"
}
```

### 3. Information Endpoints

- **GET** `/`: API overview and capabilities
- **GET** `/health`: Health check
- **GET** `/models`: Model information and status
- **GET** `/docs`: Interactive API documentation

## 🎯 Model Performance

The mock models are trained on realistic synthetic data with:
- **2000 sequences** of 48-hour periods
- **Seasonal patterns** (yearly cycles)
- **Daily patterns** (rush hour peaks)
- **Weekly patterns** (weekend differences)
- **Meteorological influences**

Example performance (mock data):
- **Linear Regression**: R² ~0.85
- **Random Forest**: R² ~0.92
- **XGBoost**: R² ~0.90
- **LSTM**: Multi-output MAE ~8-12 AQI points

## 🔧 Customization

### Adding Real Data

Replace the mock model creation with real data:

1. **Data Collection**: Collect 48+ hours of historical data
2. **Feature Engineering**: Use the same 24 features per hour
3. **Model Training**: Train on your specific dataset
4. **Model Saving**: Save in the same format as mock models

### Production Deployment

For production use:

1. **Database Integration**: Store real-time data in a time-series database
2. **Data Pipeline**: Automated data collection from sensors/APIs
3. **Model Updates**: Regular retraining with new data
4. **Monitoring**: API performance and prediction accuracy tracking

### Environment Variables

```bash
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=INFO

# Model Configuration  
MODEL_PATH=./models
PREDICTION_HORIZONS=8,12,24
```

## 🧪 Testing

The `test_new_api.py` script provides comprehensive testing:

```bash
python test_new_api.py
```

Tests include:
- ✅ API health checks
- ✅ Model loading verification  
- ✅ Current reading predictions
- ✅ Full historical data predictions
- ✅ Error handling
- ✅ Response format validation

## 📊 Example Usage

### Python Client

```python
import requests
from datetime import datetime

# Current reading prediction
current_data = {
    "CO": 0.6,
    "NO2": 28.5, 
    "SO2": 9.2,
    "O3": 42.1,
    "PM25": 22.8,
    "PM10": 38.4,
    "AQI": 72.3
}

response = requests.post(
    "http://127.0.0.1:8000/predict_from_current/lstm",
    json=current_data
)

predictions = response.json()
print(f"8h forecast: {predictions['predictions']['8_hours']['aqi']}")
print(f"12h forecast: {predictions['predictions']['12_hours']['aqi']}")  
print(f"24h forecast: {predictions['predictions']['24_hours']['aqi']}")
```

### JavaScript/Frontend

```javascript
const currentReading = {
  CO: 0.6,
  NO2: 28.5,
  SO2: 9.2,
  O3: 42.1,
  PM25: 22.8,
  PM10: 38.4,
  AQI: 72.3
};

fetch('http://127.0.0.1:8000/predict_from_current/lstm', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(currentReading)
})
.then(response => response.json())
.then(data => {
  console.log('8h forecast:', data.predictions['8_hours']);
  console.log('12h forecast:', data.predictions['12_hours']);
  console.log('24h forecast:', data.predictions['24_hours']);
});
```

## 🔄 Migration from v1.0

Key changes when upgrading:

1. **Input Format**: Now requires 48 hours × 24 features instead of simple feature array
2. **Output Format**: Returns multiple predictions (8h, 12h, 24h) instead of single value
3. **New Endpoint**: Use `/predict_from_current/` for simplified input
4. **Model Files**: Recreate models using new `create_mock_models.py`

## 📈 Future Enhancements

- **Real-time data integration** with environmental sensor APIs
- **Ensemble predictions** combining multiple models
- **Uncertainty estimation** with prediction confidence intervals
- **Spatial predictions** for multiple geographic locations
- **Weather integration** for improved meteorological context
- **Alert system** for unhealthy air quality predictions

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For questions or issues:
- Check the `/docs` endpoint for interactive API documentation
- Review the test script for usage examples
- Open an issue on the project repository
