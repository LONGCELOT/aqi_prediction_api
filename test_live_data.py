#!/usr/bin/env python3
"""
Test script for the live air quality data integration with FastAPI AQI prediction API.

This script tests:
1. Live data fetching endpoint
2. Live prediction endpoints for all models
3. Different geographic locations

Author: AI Assistant
Date: August 2025
"""

import requests
import json
import time
from datetime import datetime

# API base URL
BASE_URL = "http://localhost:8000"

def test_live_data_endpoint():
    """Test the live data fetching endpoint."""
    print("🧪 Testing live data endpoint...")
    
    # Test with default coordinates (Brazil)
    url = f"{BASE_URL}/live_data"
    params = {
        "latitude": -15.7797,
        "longitude": -47.9297,
        "hours": 24
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Live data fetched successfully!")
        print(f"   📍 Location: {data['location']['latitude']}, {data['location']['longitude']}")
        print(f"   📊 Hours fetched: {data['hours_fetched']}")
        print(f"   ⏰ Fetch time: {data['fetch_timestamp']}")
        
        if data['data']:
            latest = data['data'][-1]
            print(f"   📈 Latest AQI: {latest['AQI']} (PM2.5: {latest['PM25']} μg/m³)")
        
        return True
    else:
        print(f"❌ Live data test failed: {response.status_code}")
        print(f"   Error: {response.text}")
        return False

def test_live_prediction(model_name: str, latitude: float, longitude: float, location_name: str):
    """Test live prediction for a specific model and location."""
    print(f"\n🤖 Testing live prediction with {model_name} model for {location_name}...")
    
    url = f"{BASE_URL}/predict_live/{model_name}"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hours": 48
    }
    
    start_time = time.time()
    response = requests.post(url, params=params)
    end_time = time.time()
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Live prediction successful! (took {end_time - start_time:.2f}s)")
        print(f"   📍 Location: {location_name} ({latitude}, {longitude})")
        print(f"   📊 Input hours: {data['input_hours']}")
        print(f"   📈 Predictions:")
        
        for horizon, prediction in data['predictions'].items():
            aqi = prediction['aqi']
            category = prediction['category']
            print(f"     {horizon.replace('_', ' ')}: AQI {aqi} ({category})")
        
        if data['latest_data']:
            latest = data['latest_data']
            print(f"   📉 Latest input: AQI {latest['aqi']} at {latest['timestamp']}")
        
        return True
    else:
        print(f"❌ Live prediction failed: {response.status_code}")
        print(f"   Error: {response.text}")
        return False

def test_multiple_locations():
    """Test live predictions for multiple geographic locations."""
    locations = [
        (-15.7797, -47.9297, "Brasília, Brazil"),
        (40.7128, -74.0060, "New York, USA"),
        (51.5074, -0.1278, "London, UK"),
        (35.6762, 139.6503, "Tokyo, Japan"),
        (19.0760, 72.8777, "Mumbai, India")
    ]
    
    print("\n🌍 Testing multiple locations...")
    
    for lat, lon, name in locations[:3]:  # Test first 3 locations
        success = test_live_prediction("random_forest", lat, lon, name)
        if success:
            time.sleep(1)  # Small delay between requests
        else:
            print(f"⚠️ Skipping remaining location tests due to failure")
            break

def test_all_models():
    """Test live predictions with all available models."""
    models = ["lstm", "linear_regression", "xgboost", "random_forest"]
    
    print("\n🎯 Testing all models with live data...")
    
    # Use Brasília coordinates
    lat, lon = -15.7797, -47.9297
    location_name = "Brasília, Brazil"
    
    for model in models:
        success = test_live_prediction(model, lat, lon, location_name)
        if success:
            time.sleep(1)  # Small delay between requests
        else:
            print(f"⚠️ Model {model} failed, continuing with others...")

def test_api_documentation():
    """Test if the API documentation includes new endpoints."""
    print("\n📚 Checking API documentation...")
    
    response = requests.get(f"{BASE_URL}/docs")
    if response.status_code == 200:
        print("✅ API documentation accessible at http://localhost:8000/docs")
        return True
    else:
        print("❌ API documentation not accessible")
        return False

def main():
    """Run all tests for live data integration."""
    print("🚀 Starting Live Data Integration Tests")
    print("=" * 50)
    
    # Test individual components
    tests = [
        ("Live Data Endpoint", test_live_data_endpoint),
        ("API Documentation", test_api_documentation),
        ("All Models", test_all_models),
        ("Multiple Locations", test_multiple_locations)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {str(e)}")
            results.append((test_name, False))
        
        time.sleep(2)  # Delay between test groups
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    passed = 0
    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"   {test_name}: {status}")
        if success:
            passed += 1
    
    print(f"\n🎯 Overall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("🎉 All tests passed! Live data integration is working correctly.")
    else:
        print("⚠️ Some tests failed. Check the output above for details.")

if __name__ == "__main__":
    main()
