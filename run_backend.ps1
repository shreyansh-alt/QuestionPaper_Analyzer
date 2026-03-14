                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                # Start Exam Predictor Backend (FastAPI) - PowerShell
# Simply run: .\run_backend.ps1

Set-Location $PSScriptRoot

# Run FastAPI backend using python
Write-Host ""
Write-Host "Starting FastAPI Backend Server..." -ForegroundColor Green
Write-Host "Access API at: http://localhost:8000" -ForegroundColor Cyan
Write-Host "API Documentation: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""

& .\venv\Scripts\python.exe backend.py
