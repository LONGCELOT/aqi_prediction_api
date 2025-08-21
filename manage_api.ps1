# PowerShell script to manage the AQI Prediction API
# Usage: .\manage_api.ps1 [action]
# Actions: start, test, install, help

param(
    [string]$Action = "help"
)

$ProjectDir = "d:\CamTech\Y3T2\AI & its application\FastAPI\aqi_prediction_api"
$ApiUrl = "http://127.0.0.1:8000"

function Show-Help {
    Write-Host "🌍 AQI Prediction API Management Script" -ForegroundColor Green
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Usage: .\manage_api.ps1 [action]" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Available Actions:" -ForegroundColor Cyan
    Write-Host "  install  - Install Python dependencies" -ForegroundColor White
    Write-Host "  models   - Create mock models for testing" -ForegroundColor White
    Write-Host "  start    - Start the FastAPI server" -ForegroundColor White
    Write-Host "  test     - Test the API endpoints" -ForegroundColor White
    Write-Host "  docs     - Open API documentation in browser" -ForegroundColor White
    Write-Host "  status   - Check if API is running" -ForegroundColor White
    Write-Host "  help     - Show this help message" -ForegroundColor White
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Cyan
    Write-Host "  .\manage_api.ps1 install" -ForegroundColor Gray
    Write-Host "  .\manage_api.ps1 start" -ForegroundColor Gray
    Write-Host "  .\manage_api.ps1 test" -ForegroundColor Gray
}

function Install-Dependencies {
    Write-Host "📦 Installing Python dependencies..." -ForegroundColor Yellow
    Set-Location $ProjectDir
    python -m pip install -r requirements.txt
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Dependencies installed successfully!" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
    }
}

function New-Models {
    Write-Host "🤖 Creating mock models..." -ForegroundColor Yellow
    Set-Location $ProjectDir
    python create_mock_models.py
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Mock models created successfully!" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to create models" -ForegroundColor Red
    }
}

function Start-API {
    Write-Host "🚀 Starting FastAPI server..." -ForegroundColor Yellow
    Write-Host "The API will be available at: $ApiUrl" -ForegroundColor Cyan
    Write-Host "API Documentation: $ApiUrl/docs" -ForegroundColor Cyan
    Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
    Write-Host ""
    Set-Location $ProjectDir
    python main.py
}

function Test-API {
    Write-Host "🧪 Testing API endpoints..." -ForegroundColor Yellow
    Set-Location $ProjectDir
    python test_api.py
}

function Open-Docs {
    Write-Host "📖 Opening API documentation..." -ForegroundColor Yellow
    Start-Process "$ApiUrl/docs"
}

function Test-Status {
    Write-Host "🔍 Checking API status..." -ForegroundColor Yellow
    try {
        $response = Invoke-RestMethod -Uri "$ApiUrl/health" -Method Get -TimeoutSec 5
        Write-Host "✅ API is running!" -ForegroundColor Green
        Write-Host "Status: $($response.status)" -ForegroundColor Cyan
        Write-Host "Loaded Models: $($response.loaded_models -join ', ')" -ForegroundColor Cyan
    } catch {
        Write-Host "❌ API is not running or not accessible" -ForegroundColor Red
        Write-Host "Start the API with: .\manage_api.ps1 start" -ForegroundColor Yellow
    }
}

# Main script logic
switch ($Action.ToLower()) {
    "install" { Install-Dependencies }
    "models" { New-Models }
    "start" { Start-API }
    "test" { Test-API }
    "docs" { Open-Docs }
    "status" { Test-Status }
    "help" { Show-Help }
    default { 
        Write-Host "❌ Unknown action: $Action" -ForegroundColor Red
        Write-Host ""
        Show-Help 
    }
}
