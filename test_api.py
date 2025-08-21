"""
Test script for AQI Prediction API

This script tests various endpoints of the FastAPI application.
Run this after starting the server to verify everything works correctly.

Usage:
    python test_api.py
"""

import requests
import json
import time
from typing import Dict, Any

# API configuration
BASE_URL = "http://127.0.0.1:8000"

def test_endpoint(method: str, endpoint: str, data: Dict = None, expected_status: int = 200) -> Dict[str, Any]:
    """
    Test a specific API endpoint.
    
    Args:
        method (str): HTTP method (GET, POST)
        endpoint (str): API endpoint path
        data (dict): Request data for POST requests
        expected_status (int): Expected HTTP status code
    
    Returns:
        dict: Test result
    """
    url = f"{BASE_URL}{endpoint}"
    
    try:
        if method.upper() == "GET":
            response = requests.get(url, timeout=10)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, timeout=10)
        else:
            return {"success": False, "error": f"Unsupported method: {method}"}
        
        success = response.status_code == expected_status
        
        return {
            "success": success,
            "status_code": response.status_code,
            "response": response.json() if response.content else {},
            "url": url
        }
        
    except requests.exceptions.ConnectionError:
        return {"success": False, "error": "Cannot connect to API. Is the server running?"}
    except requests.exceptions.Timeout:
        return {"success": False, "error": "Request timed out"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def print_test_result(test_name: str, result: Dict[str, Any]):
    """Print formatted test result."""
    print(f"\n🧪 {test_name}")
    print("-" * 50)
    
    if result["success"]:
        print("✅ PASSED")
        if "response" in result:
            print(f"Response: {json.dumps(result['response'], indent=2)}")
    else:
        print("❌ FAILED")
        if "error" in result:
            print(f"Error: {result['error']}")
        elif "status_code" in result:
            print(f"Status Code: {result['status_code']}")
            print(f"Response: {result.get('response', 'No response')}")

def main():
    """Run all API tests."""
    print("🚀 Starting AQI Prediction API Tests")
    print("=" * 60)
    
    # Test 1: Root endpoint
    result = test_endpoint("GET", "/")
    print_test_result("Root Endpoint", result)
    
    # Test 2: Health check
    result = test_endpoint("GET", "/health")
    print_test_result("Health Check", result)
    
    # Test 3: List models
    result = test_endpoint("GET", "/models")
    print_test_result("List Models", result)
    
    # Test 4: Invalid model prediction (should fail)
    test_data = {"features": [25.5, 60.2, 1013.25, 45.0, 12.8]}
    result = test_endpoint("POST", "/predict_aqi/invalid_model", test_data, 400)
    print_test_result("Invalid Model (Expected Failure)", result)
    
    # Test 5: Linear regression prediction (if model is loaded)
    result = test_endpoint("POST", "/predict_aqi/linear_regression", test_data)
    print_test_result("Linear Regression Prediction", result)
    
    # Test 6: Random forest prediction (if model is loaded)
    result = test_endpoint("POST", "/predict_aqi/random_forest", test_data)
    print_test_result("Random Forest Prediction", result)
    
    # Test 7: XGBoost prediction (if model is loaded)
    result = test_endpoint("POST", "/predict_aqi/xgboost", test_data)
    print_test_result("XGBoost Prediction", result)
    
    # Test 8: LSTM prediction with sequence data (if model is loaded)
    lstm_data = {
        "features": [25.5, 60.2, 1013.25, 45.0, 12.8],
        "sequence": [
            [25.5, 60.2],
            [26.1, 58.9],
            [24.8, 62.1],
            [25.0, 61.0],
            [26.5, 59.5]
        ]
    }
    result = test_endpoint("POST", "/predict_aqi/lstm", lstm_data)
    print_test_result("LSTM Prediction", result)
    
    # Test 9: LSTM prediction without sequence (should fail)
    result = test_endpoint("POST", "/predict_aqi/lstm", test_data, 400)
    print_test_result("LSTM Without Sequence (Expected Failure)", result)
    
    print("\n" + "=" * 60)
    print("🏁 API Testing Complete!")
    print("\nIf some tests failed, it might be because:")
    print("1. The server is not running (start with 'python main.py')")
    print("2. Model files are missing (run 'python create_mock_models.py')")
    print("3. Dependencies are not installed (run 'pip install -r requirements.txt')")

if __name__ == "__main__":
    main()
