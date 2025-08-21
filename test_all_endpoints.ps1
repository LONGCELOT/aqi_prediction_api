# PowerShell Script to Test All AQI Prediction API Endpoints
# Run this script while your FastAPI server is running

$ApiBase = "http://127.0.0.1:8000"

Write-Host "🌍 Testing AQI Prediction API" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green
Write-Host ""

# Test 1: Root endpoint
Write-Host "📋 Test 1: Welcome Message" -ForegroundColor Cyan
try {
    $response = Invoke-RestMethod -Uri "$ApiBase/" -Method Get
    Write-Host "✅ SUCCESS" -ForegroundColor Green
    Write-Host "Message: $($response.message)" -ForegroundColor White
    Write-Host "Available Models: $($response.available_models -join ', ')" -ForegroundColor White
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 2: Health check
Write-Host "🏥 Test 2: Health Check" -ForegroundColor Cyan
try {
    $response = Invoke-RestMethod -Uri "$ApiBase/health" -Method Get
    Write-Host "✅ SUCCESS" -ForegroundColor Green
    Write-Host "Status: $($response.status)" -ForegroundColor White
    Write-Host "Loaded Models: $($response.loaded_models -join ', ')" -ForegroundColor White
    Write-Host "Total Models: $($response.total_models)" -ForegroundColor White
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 3: List models
Write-Host "📊 Test 3: List Models" -ForegroundColor Cyan
try {
    $response = Invoke-RestMethod -Uri "$ApiBase/models" -Method Get
    Write-Host "✅ SUCCESS" -ForegroundColor Green
    Write-Host "Total Loaded: $($response.total_loaded)" -ForegroundColor White
    
    foreach ($model in $response.available_models.PSObject.Properties) {
        $name = $model.Name
        $loaded = $model.Value.loaded
        $type = $model.Value.type
        $status = if ($loaded) { "✅ Loaded" } else { "❌ Not Loaded" }
        Write-Host "  - $name ($type): $status" -ForegroundColor White
    }
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Sample feature data for testing
$testFeatures = @(25.5, 60.2, 1013.25, 45.0, 12.8)

# Test 4: Linear Regression prediction
Write-Host "🔢 Test 4: Linear Regression Prediction" -ForegroundColor Cyan
try {
    $body = @{
        features = $testFeatures
    } | ConvertTo-Json
    
    $response = Invoke-RestMethod -Uri "$ApiBase/predict_aqi/linear_regression" -Method Post -Body $body -ContentType "application/json"
    Write-Host "✅ SUCCESS" -ForegroundColor Green
    Write-Host "Model: $($response.model_name)" -ForegroundColor White
    Write-Host "Predicted AQI: $($response.predicted_aqi)" -ForegroundColor White
    Write-Host "Category: $($response.aqi_category)" -ForegroundColor White
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 5: XGBoost prediction
Write-Host "🌲 Test 5: XGBoost Prediction" -ForegroundColor Cyan
try {
    $body = @{
        features = $testFeatures
    } | ConvertTo-Json
    
    $response = Invoke-RestMethod -Uri "$ApiBase/predict_aqi/xgboost" -Method Post -Body $body -ContentType "application/json"
    Write-Host "✅ SUCCESS" -ForegroundColor Green
    Write-Host "Model: $($response.model_name)" -ForegroundColor White
    Write-Host "Predicted AQI: $($response.predicted_aqi)" -ForegroundColor White
    Write-Host "Category: $($response.aqi_category)" -ForegroundColor White
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 6: Random Forest prediction
Write-Host "🌳 Test 6: Random Forest Prediction" -ForegroundColor Cyan
try {
    $body = @{
        features = $testFeatures
    } | ConvertTo-Json
    
    $response = Invoke-RestMethod -Uri "$ApiBase/predict_aqi/random_forest" -Method Post -Body $body -ContentType "application/json"
    Write-Host "✅ SUCCESS" -ForegroundColor Green
    Write-Host "Model: $($response.model_name)" -ForegroundColor White
    Write-Host "Predicted AQI: $($response.predicted_aqi)" -ForegroundColor White
    Write-Host "Category: $($response.aqi_category)" -ForegroundColor White
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 7: LSTM prediction
Write-Host "🧠 Test 7: LSTM Prediction" -ForegroundColor Cyan
try {
    $body = @{
        features = $testFeatures
        sequence = @(
            @(25.5, 60.2),
            @(26.1, 58.9), 
            @(24.8, 62.1),
            @(25.0, 61.0),
            @(26.5, 59.5)
        )
    } | ConvertTo-Json -Depth 3
    
    $response = Invoke-RestMethod -Uri "$ApiBase/predict_aqi/lstm" -Method Post -Body $body -ContentType "application/json"
    Write-Host "✅ SUCCESS" -ForegroundColor Green
    Write-Host "Model: $($response.model_name)" -ForegroundColor White
    Write-Host "Predicted AQI: $($response.predicted_aqi)" -ForegroundColor White
    Write-Host "Category: $($response.aqi_category)" -ForegroundColor White
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 8: Invalid model (should fail)
Write-Host "❓ Test 8: Invalid Model (Expected to Fail)" -ForegroundColor Yellow
try {
    $body = @{
        features = $testFeatures
    } | ConvertTo-Json
    
    $response = Invoke-RestMethod -Uri "$ApiBase/predict_aqi/invalid_model" -Method Post -Body $body -ContentType "application/json"
    Write-Host "❌ UNEXPECTED SUCCESS - This should have failed" -ForegroundColor Red
} catch {
    Write-Host "✅ EXPECTED FAILURE" -ForegroundColor Green
    Write-Host "Error (as expected): Invalid model name" -ForegroundColor Gray
}
Write-Host ""

Write-Host "🎉 API Testing Complete!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green
Write-Host ""
Write-Host "📖 Open http://127.0.0.1:8000/docs for interactive testing" -ForegroundColor Cyan
Write-Host "📊 Visit http://127.0.0.1:8000/health to check API status" -ForegroundColor Cyan
