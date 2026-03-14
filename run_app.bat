@echo off
REM Quick start script for Exam Predictor Streamlit App
REM Simply run: run_app.bat

cd /d "%~dp0"

REM Run Streamlit using python -m
echo Starting Exam Predictor...
venv\Scripts\python.exe -m streamlit run app.py --logger.level=error
