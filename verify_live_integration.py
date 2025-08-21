#!/usr/bin/env python3
"""
Quick verification that live data integration is working.
This demonstrates the functionality without starting/stopping servers.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import (
    fetch_live_air_quality_data, 
    process_historical_data, 
    calculate_aqi_from_pollutants,
    get_aqi_category,
    models  # Use the global models dict directly
)
from datetime import datetime

def test_live_integration():
    """Test the complete live data integration pipeline."""
    print("🧪 Testing Live Air Quality Data Integration")
    print("=" * 50)
    
    # Test 1: Live data fetching
    print("\n1️⃣ Testing live data fetching...")
    try:
        live_data = fetch_live_air_quality_data(-15.7797, -47.9297, 24)
        print(f"✅ Successfully fetched {len(live_data)} hours of live data")
        
        if live_data:
            latest = live_data[-1]
            print(f"   📊 Latest data: AQI {latest.AQI:.2f} at {latest.timestamp}")
            print(f"   🌫️ PM2.5: {latest.PM25} μg/m³, PM10: {latest.PM10} μg/m³")
        
    except Exception as e:
        print(f"❌ Live data fetching failed: {str(e)}")
        return False
    
    # Test 2: AQI calculation
    print("\n2️⃣ Testing AQI calculation...")
    try:
        test_aqi = calculate_aqi_from_pollutants(25.5, 45.2, 120.0, 35.0, 15.0, 8.5)
        print(f"✅ AQI calculation working: {test_aqi:.2f} ({get_aqi_category(test_aqi)})")
    except Exception as e:
        print(f"❌ AQI calculation failed: {str(e)}")
        return False
    
    # Test 3: Data processing
    print("\n3️⃣ Testing data processing...")
    try:
        processed_data = process_historical_data(live_data, datetime.now().isoformat())
        print(f"✅ Data processing successful: {processed_data.shape}")
        print(f"   📈 Features per hour: {processed_data.shape[1]}")
        print(f"   ⏱️ Time series length: {processed_data.shape[0]} hours")
    except Exception as e:
        print(f"❌ Data processing failed: {str(e)}")
        return False
    
    # Test 4: Model loading and prediction
    print("\n4️⃣ Testing model predictions...")
    try:
        # Load models manually for testing
        import joblib
        import tensorflow as tf
        
        test_models = {}
        
        # Load Random Forest model
        rf_models = {}
        for horizon in ['8h', '12h', '24h']:
            model_path = f"models/random_forest_model.joblib"
            if os.path.exists(model_path):
                loaded_model = joblib.load(model_path)
                if hasattr(loaded_model, 'predict'):
                    rf_models[horizon] = loaded_model
                else:
                    # It's a dictionary with horizons
                    rf_models = loaded_model
                    break
        
        if rf_models:
            input_data = processed_data.reshape(1, -1)
            
            pred_8h = float(rf_models['8h'].predict(input_data)[0])
            pred_12h = float(rf_models['12h'].predict(input_data)[0])
            pred_24h = float(rf_models['24h'].predict(input_data)[0])
            
            print(f"✅ Random Forest predictions successful:")
            print(f"   🕐 8h:  AQI {pred_8h:.2f} ({get_aqi_category(pred_8h)})")
            print(f"   🕐 12h: AQI {pred_12h:.2f} ({get_aqi_category(pred_12h)})")
            print(f"   🕐 24h: AQI {pred_24h:.2f} ({get_aqi_category(pred_24h)})")
            
        else:
            print(f"❌ Random Forest model not found")
            return False
            
    except Exception as e:
        print(f"❌ Model prediction failed: {str(e)}")
        return False
    
    # Success summary
    print("\n" + "=" * 50)
    print("🎉 All tests passed! Live data integration is working perfectly!")
    print("\n📋 Summary:")
    print(f"   ✅ Live data fetching from Open-Meteo API")
    print(f"   ✅ AQI calculation from pollutant concentrations")
    print(f"   ✅ Time-series data processing with feature engineering")
    print(f"   ✅ Multi-horizon AQI predictions (8h, 12h, 24h)")
    print(f"\n🌍 Ready for global air quality predictions!")
    
    return True

if __name__ == "__main__":
    success = test_live_integration()
    sys.exit(0 if success else 1)
