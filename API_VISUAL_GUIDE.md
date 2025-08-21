# 🎯 **AQI Prediction API - Visual Guide**

## 📡 **API Architecture Overview**

```
┌─────────────────────────────────────────────────────────────┐
│                   AQI Prediction API                       │
│                http://127.0.0.1:8000                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    7 Available Endpoints                   │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
    ┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
    │   Information   │ │ Prediction  │ │   Health &      │
    │   Endpoints     │ │ Endpoints   │ │   Monitoring    │
    │       (1)       │ │     (4)     │ │       (2)       │
    └─────────────────┘ └─────────────┘ └─────────────────┘
              │               │               │
              ▼               ▼               ▼
    ┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
    │   GET /         │ │   POST      │ │  GET /health    │
    │   (Welcome)     │ │ /predict_   │ │  GET /models    │
    └─────────────────┘ │    aqi/     │ └─────────────────┘
                        │ {model}     │
                        └─────────────┘
                              │
              ┌───────────────┼─────────────────┐
              │               │                 │
              ▼               ▼                 ▼
    ┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
    │ linear_         │ │  xgboost    │ │ random_forest   │
    │ regression      │ │             │ │                 │
    └─────────────────┘ └─────────────┘ └─────────────────┘
              │               │                 │
              ▼               ▼                 ▼
    ┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
    │ Features Array  │ │Features     │ │ Features Array  │
    │ [temp, humid,   │ │Array        │ │ [temp, humid,   │
    │  pressure,      │ │[5 values]   │ │  pressure,      │
    │  pm25, pm10]    │ │             │ │  pm25, pm10]    │
    └─────────────────┘ └─────────────┘ └─────────────────┘
              │               │                 │
              ▼               ▼                 ▼
    ┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
    │ AQI Prediction  │ │AQI          │ │ AQI Prediction  │
    │ + Category      │ │Prediction   │ │ + Category      │
    └─────────────────┘ └─────────────┘ └─────────────────┘

                        ┌─────────────┐
                        │    LSTM     │
                        │             │
                        └─────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ Sequence Data   │
                    │ [[t1_f1, t1_f2],│
                    │  [t2_f1, t2_f2],│
                    │  [t3_f1, t3_f2]]│
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ AQI Prediction  │
                    │ + Category      │
                    └─────────────────┘
```

## 🔄 **Request Flow Diagram**

```
User Request ──┐
               │
               ▼
    ┌─────────────────────────┐
    │   Choose Endpoint       │
    │                         │
    │ • GET /                 │     ┌─── Information
    │ • GET /health           │ ────┤
    │ • GET /models           │     └─── & Status
    │                         │
    │ • POST /predict_aqi/    │     ┌─── Model
    │   - linear_regression   │     │    Selection
    │   - xgboost             │ ────┤    & 
    │   - random_forest       │     │    Prediction
    │   - lstm                │     └───
    └─────────────────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │    Prepare Input        │
    │                         │
    │ For Linear/XGBoost/RF:  │
    │ {"features": [5 nums]}  │
    │                         │
    │ For LSTM:               │
    │ {"features": [5 nums],  │
    │  "sequence": [[...],    │
    │               [...],    │
    │               [...]]}   │
    └─────────────────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │   API Processing        │
    │                         │
    │ 1. Validate input       │
    │ 2. Load specific model  │
    │ 3. Make prediction      │
    │ 4. Calculate category   │
    │ 5. Format response      │
    └─────────────────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │      Response           │
    │                         │
    │ {                       │
    │   "model_name": "...",  │
    │   "predicted_aqi": ##,  │
    │   "aqi_category": "...",│
    │   "input_features": #,  │
    │   "timestamp": "..."    │
    │ }                       │
    └─────────────────────────┘
```

## 📊 **Model Comparison Table**

| Model | Endpoint | Input Type | Use Case | Speed | Accuracy |
|-------|----------|------------|----------|-------|----------|
| **Linear Regression** | `/predict_aqi/linear_regression` | Features Array | Quick baseline | ⚡⚡⚡ | ⭐⭐ |
| **XGBoost** | `/predict_aqi/xgboost` | Features Array | High accuracy | ⚡⚡ | ⭐⭐⭐⭐ |
| **Random Forest** | `/predict_aqi/random_forest` | Features Array | Robust predictions | ⚡⚡ | ⭐⭐⭐ |
| **LSTM** | `/predict_aqi/lstm` | Sequence Data | Time series patterns | ⚡ | ⭐⭐⭐⭐⭐ |

## 🎯 **Production Workflow**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  1. Start API   │───▶│  2. Test API    │───▶│ 3. Use in App   │
│                 │    │                 │    │                 │
│ python main.py  │    │ Visit /docs     │    │ Send HTTP       │
│                 │    │ Test endpoints  │    │ requests        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ Server runs on  │    │ Interactive UI  │    │ Get AQI         │
│ localhost:8000  │    │ for testing     │    │ predictions     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚀 **Quick Start Commands**

```bash
# 1. Navigate to project
cd "d:\CamTech\Y3T2\AI & its application\FastAPI\aqi_prediction_api"

# 2. Start server (ONLY command needed!)
python main.py

# 3. Open browser and go to:
# http://127.0.0.1:8000/docs

# 4. Test any endpoint by clicking "Try it out"
```

## 🎪 **Example API Calls**

### **Quick Health Check**
```
GET http://127.0.0.1:8000/health
Response: {"status": "healthy", "loaded_models": [...]}
```

### **XGBoost Prediction**
```
POST http://127.0.0.1:8000/predict_aqi/xgboost
Body: {"features": [25.5, 60.2, 1013.25, 45.0, 12.8]}
Response: {"model_name": "xgboost", "predicted_aqi": 87.3, ...}
```

### **LSTM Prediction**
```
POST http://127.0.0.1:8000/predict_aqi/lstm
Body: {
  "features": [25.5, 60.2, 1013.25, 45.0, 12.8],
  "sequence": [[25.5, 60.2], [26.1, 58.9], [24.8, 62.1]]
}
Response: {"model_name": "lstm", "predicted_aqi": 94.2, ...}
```

---

**🎉 Your FastAPI is ready! Just run `python main.py` and start predicting AQI!**
