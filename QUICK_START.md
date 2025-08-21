# 🚀 Quick Start Guide - AQI Prediction API

## 📋 **Production Setup (After Training Your Models)**

### **Step 1: Prepare Your Models**
Save your trained models with these exact names:
```bash
models/
├── lstm_model.keras          # Your LSTM model (.keras or .h5)
├── linear_reg_model.joblib   # Your Linear Regression model
├── xgboost_model.joblib      # Your XGBoost model
└── random_forest_model.joblib # Your Random Forest model
```

### **Step 2: Clean Up Test Files (Optional)**
Remove testing files you don't need:
```bash
# Delete these files after you have real models:
del models\*.placeholder
del create_mock_models.py
del test_api.py
```

### **Step 3: Start the API (Production)**
```bash
# Navigate to project directory
cd "d:\CamTech\Y3T2\AI & its application\FastAPI\aqi_prediction_api"

# Run ONLY this command:
python main.py
```

### **Step 4: Access Your API**
- **API Server**: http://127.0.0.1:8000
- **Interactive Docs**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc

---

## 🌐 **Complete API Reference**

### **📊 Available Endpoints (7 Total)**

| Endpoint | Method | Purpose | Response |
|----------|---------|---------|----------|
| `/` | GET | Welcome message | API info |
| `/health` | GET | Health check | Status & loaded models |
| `/models` | GET | List available models | Model information |
| `/predict_aqi/lstm` | POST | LSTM predictions | AQI prediction |
| `/predict_aqi/linear_regression` | POST | Linear Regression predictions | AQI prediction |
| `/predict_aqi/xgboost` | POST | XGBoost predictions | AQI prediction |
| `/predict_aqi/random_forest` | POST | Random Forest predictions | AQI prediction |

---

## 🎯 **How Each Model API Works**

### **1. Information Endpoints (3 endpoints)**

#### **GET /** - Welcome & API Info
```bash
# URL: http://127.0.0.1:8000/
# Method: GET
# No input needed

# Response example:
{
  "message": "Welcome to AQI Prediction API! 🌍",
  "description": "Predict Air Quality Index using various ML models",
  "available_models": ["lstm", "linear_regression", "xgboost", "random_forest"],
  "status": "active"
}
```

#### **GET /health** - Check API Status
```bash
# URL: http://127.0.0.1:8000/health
# Method: GET
# No input needed

# Response example:
{
  "status": "healthy",
  "loaded_models": ["lstm", "linear_regression", "xgboost", "random_forest"],
  "total_models": 4
}
```

#### **GET /models** - List All Models
```bash
# URL: http://127.0.0.1:8000/models
# Method: GET
# No input needed

# Response example:
{
  "available_models": {
    "lstm": {"loaded": true, "type": "neural_network"},
    "linear_regression": {"loaded": true, "type": "linear"},
    "xgboost": {"loaded": true, "type": "tree_based"},
    "random_forest": {"loaded": true, "type": "tree_based"}
  },
  "total_loaded": 4
}
```

### **2. Prediction Endpoints (4 endpoints)**

#### **POST /predict_aqi/linear_regression** - Linear Regression Model
```bash
# URL: http://127.0.0.1:8000/predict_aqi/linear_regression
# Method: POST
# Content-Type: application/json

# Input format:
{
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8]
}

# Response example:
{
  "model_name": "linear_regression",
  "predicted_aqi": 87.34,
  "aqi_category": "Moderate",
  "input_features_count": 5,
  "timestamp": "2025-08-20T00:00:00Z"
}
```

#### **POST /predict_aqi/xgboost** - XGBoost Model
```bash
# URL: http://127.0.0.1:8000/predict_aqi/xgboost
# Method: POST
# Content-Type: application/json

# Input format:
{
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8]
}

# Response example:
{
  "model_name": "xgboost",
  "predicted_aqi": 92.15,
  "aqi_category": "Moderate", 
  "input_features_count": 5,
  "timestamp": "2025-08-20T00:00:00Z"
}
```

#### **POST /predict_aqi/random_forest** - Random Forest Model
```bash
# URL: http://127.0.0.1:8000/predict_aqi/random_forest
# Method: POST
# Content-Type: application/json

# Input format:
{
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8]
}

# Response example:
{
  "model_name": "random_forest",
  "predicted_aqi": 89.67,
  "aqi_category": "Moderate",
  "input_features_count": 5,
  "timestamp": "2025-08-20T00:00:00Z"
}
```

#### **POST /predict_aqi/lstm** - LSTM Neural Network Model
```bash
# URL: http://127.0.0.1:8000/predict_aqi/lstm
# Method: POST
# Content-Type: application/json

# Input format (needs sequence data):
{
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8],
  "sequence": [
    [25.5, 60.2],    # Timestep 1
    [26.1, 58.9],    # Timestep 2  
    [24.8, 62.1],    # Timestep 3
    [25.0, 61.0],    # Timestep 4
    [26.5, 59.5]     # Timestep 5
  ]
}

# Response example:
{
  "model_name": "lstm",
  "predicted_aqi": 94.23,
  "aqi_category": "Moderate",
  "input_features_count": 5,
  "timestamp": "2025-08-20T00:00:00Z"
}
```

---

## � **How the Models Work**

### **Model Selection Process**
1. **Each endpoint uses ONE model only**
2. **No model combining** - you choose which model to use
3. **Different URLs** = Different models
4. **Same input format** for Linear/XGBoost/Random Forest
5. **Special input format** for LSTM (needs sequence data)

### **Input Data Formats**

#### **For Linear Regression, XGBoost, Random Forest:**
```json
{
  "features": [
    25.5,     // Temperature (°C)
    60.2,     // Humidity (%)
    1013.25,  // Pressure (hPa)
    45.0,     // PM2.5 (μg/m³)
    12.8      // PM10 (μg/m³)
  ]
}
```

#### **For LSTM Model:**
```json
{
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8],
  "sequence": [
    [25.5, 60.2],   // Previous timestep 1
    [26.1, 58.9],   // Previous timestep 2
    [24.8, 62.1],   // Previous timestep 3
    [25.0, 61.0],   // Previous timestep 4
    [26.5, 59.5]    // Current timestep
  ]
}
```

---

## 🧪 **Testing Your APIs**

### **Method 1: Interactive Docs (Easiest)**
1. Open: http://127.0.0.1:8000/docs
2. Click on any endpoint
3. Click "Try it out"
4. Fill in the JSON data
5. Click "Execute"

### **Method 2: PowerShell/Command Line**
```powershell
# Test health endpoint
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health" -Method Get

# Test XGBoost prediction
$body = @{
    features = @(25.5, 60.2, 1013.25, 45.0, 12.8)
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/predict_aqi/xgboost" -Method Post -Body $body -ContentType "application/json"
```

### **Method 3: Python Code**
```python
import requests

# Test prediction
response = requests.post(
    "http://127.0.0.1:8000/predict_aqi/xgboost",
    json={"features": [25.5, 60.2, 1013.25, 45.0, 12.8]}
)
print(response.json())
```

---

## 📈 **AQI Categories Explained**

Your API automatically categorizes predictions:

| AQI Range | Category | Description |
|-----------|----------|-------------|
| 0-50 | Good | Air quality is satisfactory |
| 51-100 | Moderate | Acceptable for most people |
| 101-150 | Unhealthy for Sensitive Groups | May cause problems for sensitive people |
| 151-200 | Unhealthy | Everyone may experience problems |
| 201-300 | Very Unhealthy | Health warnings |
| 301+ | Hazardous | Emergency conditions |

---

## ⚡ **Quick Commands Summary**

```bash
# Start API server (ONLY command needed for production)
python main.py

# Access points:
# http://127.0.0.1:8000/docs          <- Interactive testing
# http://127.0.0.1:8000/health        <- Check status
# http://127.0.0.1:8000/predict_aqi/xgboost  <- Make predictions
```

---

## 🎯 **Summary**

- **7 total endpoints**: 3 info + 4 prediction
- **4 different models**: Each has its own URL
- **Models work independently**: No combining, you choose which one
- **Same response format**: All predictions return AQI + category
- **Different input formats**: LSTM needs sequences, others need features
- **One command to run**: `python main.py`
- **Easy testing**: Use `/docs` for interactive testing

Your API is ready for production use! 🚀
    ├── ✅ xgboost_model.joblib     # XGBoost model (created)
    └── ✅ random_forest_model.joblib # Random forest (created)
```

### ✅ Features Implemented

#### 🌐 FastAPI Application (`main.py`)
- **4 ML Model Support**: LSTM, Linear Regression, XGBoost, Random Forest
- **RESTful API Endpoints**: Clean, documented endpoints
- **Data Validation**: Pydantic models for input validation
- **Error Handling**: Comprehensive error handling and logging
- **Auto Documentation**: Swagger UI at `/docs`
- **Health Monitoring**: Health check endpoints
- **AQI Categorization**: Automatic AQI category classification

#### 📊 API Endpoints
1. **`GET /`** - Welcome message and API info
2. **`GET /health`** - Health check and model status
3. **`GET /models`** - List available models
4. **`POST /predict_aqi/{model_name}`** - Make AQI predictions

#### 🤖 Mock Models (`create_mock_models.py`)
- Automatically generates trained models for testing
- Uses realistic data patterns for AQI prediction
- High-accuracy models (R² > 0.98) for demonstration

#### 🧪 Testing Suite (`test_api.py`)
- Comprehensive API endpoint testing
- Validates all model types
- Error condition testing
- Easy-to-run test suite

## 🏃‍♂️ How to Get Started

### Option 1: Quick Start (Windows)
```bash
# Double-click this file:
setup_and_run.bat
```

### Option 2: PowerShell Management
```powershell
# Install dependencies
.\manage_api.ps1 install

# Create mock models
.\manage_api.ps1 models

# Start the API
.\manage_api.ps1 start

# Test the API (in another terminal)
.\manage_api.ps1 test
```

### Option 3: Manual Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create mock models
python create_mock_models.py

# 3. Start the API
python main.py

# 4. Test the API (in another terminal)
python test_api.py
```

## 🌐 Access Your API

Once running, access these URLs:

- **API Documentation**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc
- **Health Check**: http://127.0.0.1:8000/health
- **Root Endpoint**: http://127.0.0.1:8000

## 📝 Example API Usage

### Using curl:
```bash
# Test XGBoost prediction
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

### Using Python:
```python
import requests

# Test prediction
response = requests.post(
    "http://127.0.0.1:8000/predict_aqi/random_forest",
    json={"features": [25.5, 60.2, 1013.25, 45.0, 12.8]}
)
print(response.json())
```

## 🎯 What Makes This Special

### ✨ Production-Ready Features
- **Multiple Model Support**: Switch between different ML algorithms
- **Input Flexibility**: Supports both traditional and sequential data
- **Robust Error Handling**: Graceful error messages and logging
- **Automatic Documentation**: Interactive API docs with examples
- **Health Monitoring**: Monitor API and model status
- **AQI Classification**: Not just numbers, but meaningful categories

### 🔧 Developer-Friendly
- **Easy Setup**: One-command setup with batch files
- **Comprehensive Testing**: Test suite validates all functionality
- **Clear Documentation**: Detailed README and inline comments
- **Model Management**: Easy model replacement and testing
- **Cross-Platform**: Works on Windows, Mac, and Linux

### 🚀 Ready for Extension
- **Modular Design**: Easy to add new models or features
- **Configuration**: Environment variables for customization
- **Logging**: Structured logging for monitoring and debugging
- **Version Control**: Git-ready with appropriate .gitignore

## 🎉 Success! Your API is Ready

You now have a professional-grade AQI prediction API that's ready for:
- **Development**: Test with different models and data
- **Education**: Learn FastAPI and ML model deployment
- **Production**: Deploy to cloud platforms (with real models)
- **Extension**: Add new features, models, or data sources

**Enjoy your new AQI Prediction API! 🌍**
