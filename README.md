# AQI Prediction API 🌍

A FastAPI-based web service for predicting Air Quality Index (AQI) using multiple machine learning models.

## 📋 Features

- **Multiple ML Models**: Support for LSTM, Linear Regression, XGBoost, and Random Forest models
- **RESTful API**: Clean and intuitive API endpoints
- **Automatic Documentation**: Interactive API docs via Swagger UI
- **Input Validation**: Robust data validation using Pydantic
- **Error Handling**: Comprehensive error handling and logging
- **Health Monitoring**: Health check endpoints for monitoring

## 🏗️ Project Structure

```
aqi_prediction_api/
├── requirements.txt              # Python dependencies
├── main.py                      # Main FastAPI application
├── README.md                    # This file
└── models/                      # Directory for trained ML models
    ├── lstm_model.keras         # LSTM neural network model
    ├── linear_reg_model.joblib  # Linear regression model
    ├── xgboost_model.joblib     # XGBoost model
    └── random_forest_model.joblib # Random forest model
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Navigate to project directory
cd aqi_prediction_api

# Install required packages
pip install -r requirements.txt
```

### 2. Prepare Your Models

Replace the placeholder files in the `models/` directory with your trained models:

- **LSTM Model**: Save as `models/lstm_model.keras` using `model.save()`
- **Other Models**: Save as `.joblib` files using `joblib.dump(model, filename)`

### 3. Run the Application

```bash
# Method 1: Run directly
python main.py

# Method 2: Use uvicorn
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### 4. Access the API

- **API Documentation**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc
- **Health Check**: http://127.0.0.1:8000/health

## 📊 API Endpoints

### Root Endpoint
```
GET /
```
Returns welcome message and API information.

### Health Check
```
GET /health
```
Returns API health status and loaded models.

### List Models
```
GET /models
```
Lists all available models and their loading status.

### AQI Prediction
```
POST /predict_aqi/{model_name}
```

**Supported Models:**
- `lstm` - LSTM Neural Network
- `linear_regression` - Linear Regression
- `xgboost` - XGBoost Gradient Boosting
- `random_forest` - Random Forest

**Request Body Example:**

For Linear/Tree-based models:
```json
{
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8]
}
```

For LSTM model:
```json
{
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8],
  "sequence": [
    [25.5, 60.2],
    [26.1, 58.9], 
    [24.8, 62.1]
  ]
}
```

**Response Example:**
```json
{
  "model_name": "xgboost",
  "predicted_aqi": 87.34,
  "aqi_category": "Moderate",
  "input_features_count": 5,
  "timestamp": "2025-08-20T00:00:00Z"
}
```

## 🔧 Configuration

### Environment Variables

You can customize the application using environment variables:

```bash
# Server configuration
export HOST=0.0.0.0
export PORT=8000
export LOG_LEVEL=info

# Model paths (optional)
export MODELS_DIR=./models
```

### Model Requirements

#### Input Data Format

**Linear Regression, XGBoost, Random Forest:**
- Input: List of numerical features
- Shape: `[feature1, feature2, ..., featureN]`
- Example: `[temperature, humidity, pressure, pm2.5, pm10]`

**LSTM:**
- Input: Sequential data (time series)
- Shape: `[[t1_f1, t1_f2], [t2_f1, t2_f2], ..., [tN_f1, tN_f2]]`
- Example: Last 10 time steps with 2 features each

## 🧪 Testing

### Manual Testing with curl

```bash
# Test health endpoint
curl -X GET "http://127.0.0.1:8000/health"

# Test prediction (XGBoost example)
curl -X POST "http://127.0.0.1:8000/predict_aqi/xgboost" \
  -H "Content-Type: application/json" \
  -d '{
    "features": [25.5, 60.2, 1013.25, 45.0, 12.8]
  }'

# Test LSTM prediction
curl -X POST "http://127.0.0.1:8000/predict_aqi/lstm" \
  -H "Content-Type: application/json" \
  -d '{
    "features": [25.5, 60.2, 1013.25, 45.0, 12.8],
    "sequence": [[25.5, 60.2], [26.1, 58.9], [24.8, 62.1]]
  }'
```

### Python Testing Example

```python
import requests

# Test basic prediction
response = requests.post(
    "http://127.0.0.1:8000/predict_aqi/xgboost",
    json={"features": [25.5, 60.2, 1013.25, 45.0, 12.8]}
)
print(response.json())
```

## 📈 AQI Categories

The API returns AQI categories based on standard EPA classifications:

- **0-50**: Good (Green)
- **51-100**: Moderate (Yellow)
- **101-150**: Unhealthy for Sensitive Groups (Orange)
- **151-200**: Unhealthy (Red)
- **201-300**: Very Unhealthy (Purple)
- **301+**: Hazardous (Maroon)

## 🔍 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **Model Not Found**: Check that model files exist in the `models/` directory
   ```bash
   ls -la models/
   ```

3. **Port Already in Use**: Change the port in `main.py` or kill existing processes
   ```bash
   # Windows
   netstat -ano | findstr :8000
   taskkill /PID <PID> /F
   
   # Linux/Mac
   lsof -ti:8000 | xargs kill -9
   ```

4. **Memory Issues**: Large models may require more RAM. Consider model optimization.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source. Please check the repository for license details.

## 🆘 Support

For issues and questions:
- Check the [API documentation](http://127.0.0.1:8000/docs)
- Review the troubleshooting section
- Create an issue in the repository

---

**Happy Predicting! 🌟**
