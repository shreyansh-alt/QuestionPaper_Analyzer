@echo off
REM Start Exam Predictor Backend (FastAPI)
REM Simply run: run_backend.bat

cd /d "%~dp0"

REM Run FastAPI using python
echo.
echo Starting FastAPI Backend Server...
echo Access API at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
venv\Scripts\python.exe backend.py
