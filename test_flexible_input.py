"""
Test script for flexible historical data input (1-48 hours)
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_flexible_data_input():
    """Test the API with different amounts of historical data."""
    
    test_cases = [
        {
            "name": "1 hour of data",
            "file": "test_data_1hour.json",
            "data": {
                "historical_data": [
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
                "current_timestamp": "2025-08-21T12:00:00Z"
            }
        },
        {
            "name": "2 hours of data",
            "file": "test_data_2hours.json",
            "data": None  # Will read from file
        },
        {
            "name": "12 hours of data",
            "file": None,
            "data": {
                "historical_data": [
                    {
                        "CO": 0.4 + i * 0.02,
                        "NO2": 20.0 + i * 1.5,
                        "SO2": 6.0 + i * 0.3,
                        "O3": 50.0 - i * 0.8,
                        "PM25": 15.0 + i * 1.2,
                        "PM10": 28.0 + i * 1.8,
                        "AQI": 55.0 + i * 2.1,
                        "timestamp": f"2025-08-21T{i:02d}:00:00Z"
                    }
                    for i in range(12)
                ],
                "current_timestamp": "2025-08-21T12:00:00Z"
            }
        }
    ]
    
    print("🧪 Testing Flexible Historical Data Input")
    print("=" * 50)
    
    for test_case in test_cases:
        print(f"\n📊 Testing: {test_case['name']}")
        
        # Get test data
        if test_case['file'] and test_case['data'] is None:
            try:
                with open(test_case['file'], 'r') as f:
                    data = json.load(f)
            except FileNotFoundError:
                print(f"❌ Test file {test_case['file']} not found")
                continue
        else:
            data = test_case['data']
        
        # Test with LSTM model
        try:
            response = requests.post(
                f"{BASE_URL}/predict_aqi/lstm",
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Success! Predictions:")
                print(f"   8h:  AQI {result['predictions']['8_hours']['aqi']} ({result['predictions']['8_hours']['category']})")
                print(f"   12h: AQI {result['predictions']['12_hours']['aqi']} ({result['predictions']['12_hours']['category']})")
                print(f"   24h: AQI {result['predictions']['24_hours']['aqi']} ({result['predictions']['24_hours']['category']})")
                
                # Show input data count
                input_count = len(data['historical_data'])
                print(f"   Input: {input_count} hours → Auto-padded to 48 hours")
            else:
                print(f"❌ Failed: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    test_flexible_data_input()
