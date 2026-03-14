# Quick start script for Exam Predictor Streamlit App (PowerShell)
# Simply run: .\run_app.ps1

Set-Location $PSScriptRoot

# Run Streamlit app using python -m
Write-Host "Starting Exam Predictor..." -ForegroundColor Green
& .\venv\Scripts\python.exe -m streamlit run app.py
streamlit run app.py --logger.level=error
