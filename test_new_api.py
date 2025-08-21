"""
Test script for the new AQI Prediction API with 48-hour historical data input
and multi-horizon predictions (8h, 12h, 24h).

Usage:
    python test_new_api.py
"""

import requests
import json
from datetime import datetime, timedelta
import numpy as np

# API base URL
BASE_URL = "http://127.0.0.1:8000"

def create_sample_historical_data():
    """Create 48 hours of sample historical data."""
    np.random.seed(42)
    current_time = datetime.now()
    historical_data = []
    
    # Base values with realistic daily patterns
    for i in range(48):
        hour_time = current_time - timedelta(hours=47-i)
        
        # Simulate daily pollution patterns (higher during day, rush hours)
        daily_factor = 0.8 + 0.4 * (1 + np.sin(2 * np.pi * hour_time.hour / 24)) / 2
        
        # Add some randomness
        noise = np.random.normal(1, 0.2)
        
        hour_data = {
            "CO": round(0.5 * daily_factor * noise, 2),
            "NO2": round(25.0 * daily_factor * noise, 2),
            "SO2": round(8.0 * daily_factor * noise, 2),
            "O3": round(45.0 * (2 - daily_factor) * noise, 2),  # O3 inverse pattern
            "PM25": round(20.0 * daily_factor * noise, 2),
            "PM10": round(35.0 * daily_factor * noise, 2),
            "AQI": round(65.0 * daily_factor * noise, 2),
            "timestamp": hour_time.isoformat()
        }
        historical_data.append(hour_data)
    
    return historical_data

def test_full_prediction_api():
    """Test the full prediction API with 48 hours of data."""
    print("🧪 Testing Full Prediction API...")
    print("=" * 50)
    
    historical_data = create_sample_historical_data()
    
    prediction_data = {
        "historical_data": historical_data,
        "current_timestamp": datetime.now().isoformat()
    }
    
    models = ["lstm", "linear_regression", "xgboost", "random_forest"]
    
    for model_name in models:
        print(f"\n📊 Testing {model_name} model...")
        
        try:
            response = requests.post(
                f"{BASE_URL}/predict_aqi/{model_name}",
                json=prediction_data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ {model_name} prediction successful!")
                print(f"   8h forecast:  AQI {result['predictions']['8_hours']['aqi']} ({result['predictions']['8_hours']['category']})")
                print(f"   12h forecast: AQI {result['predictions']['12_hours']['aqi']} ({result['predictions']['12_hours']['category']})")
                print(f"   24h forecast: AQI {result['predictions']['24_hours']['aqi']} ({result['predictions']['24_hours']['category']})")
            else:
                print(f"❌ {model_name} prediction failed: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection error for {model_name}: {e}")

def test_current_prediction_api():
    """Test the simplified current reading API."""
    print("\n🧪 Testing Current Reading Prediction API...")
    print("=" * 50)
    
    current_reading = {
        "CO": 0.6,
        "NO2": 28.5,
        "SO2": 9.2,
        "O3": 42.1,
        "PM25": 22.8,
        "PM10": 38.4,
        "AQI": 72.3
    }
    
    models = ["lstm", "linear_regression"]  # Test fewer models for brevity
    
    for model_name in models:
        print(f"\n📊 Testing {model_name} with current reading...")
        
        try:
            response = requests.post(
                f"{BASE_URL}/predict_from_current/{model_name}",
                json=current_reading,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ {model_name} prediction successful!")
                print(f"   8h forecast:  AQI {result['predictions']['8_hours']['aqi']} ({result['predictions']['8_hours']['category']})")
                print(f"   12h forecast: AQI {result['predictions']['12_hours']['aqi']} ({result['predictions']['12_hours']['category']})")
                print(f"   24h forecast: AQI {result['predictions']['24_hours']['aqi']} ({result['predictions']['24_hours']['category']})")
            else:
                print(f"❌ {model_name} prediction failed: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection error for {model_name}: {e}")

def test_api_info():
    """Test API information endpoints."""
    print("\n🧪 Testing API Information Endpoints...")
    print("=" * 50)
    
    # Test root endpoint
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            info = response.json()
            print("✅ Root endpoint successful!")
            print(f"   API Version: {info.get('message', 'N/A')}")
            print(f"   Available models: {info.get('available_models', [])}")
            print(f"   Input format: {info.get('input_format', 'N/A')}")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
    
    # Test models endpoint
    try:
        response = requests.get(f"{BASE_URL}/models")
        if response.status_code == 200:
            models_info = response.json()
            print("✅ Models endpoint successful!")
            print(f"   Total loaded: {models_info.get('total_loaded', 0)}")
            print(f"   Input requirements: {models_info.get('input_requirements', {})}")
        else:
            print(f"❌ Models endpoint failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")

def main():
    """Run all tests."""
    print("🚀 AQI Prediction API v2.0 Test Suite")
    print("Testing multi-horizon predictions with 48-hour historical data")
    print("=" * 70)
    
    # Check if API is running
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code != 200:
            print("❌ API is not running or not healthy!")
            print("Please start the API first: python main.py")
            return
        print("✅ API is running and healthy!")
    except requests.exceptions.RequestException:
        print("❌ Cannot connect to API!")
        print("Please start the API first: python main.py")
        return
    
    # Run tests
    test_api_info()
    test_current_prediction_api()
    test_full_prediction_api()
    
    print("\n" + "=" * 70)
    print("🎉 Test suite completed!")
    print("\n📚 API Usage Summary:")
    print("1. /predict_from_current/{model} - Simple endpoint with current readings")
    print("2. /predict_aqi/{model} - Full endpoint with 48-hour historical data")
    print("3. Both endpoints return 8h, 12h, and 24h AQI forecasts")
    print("4. Input format: 48 hours × 24 features per hour")
    print("5. Features include pollutants, time features, and derived metrics")

if __name__ == "__main__":
    main()
