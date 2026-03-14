@echo off
REM Exam Predictor Launcher
REM Windows batch script to easily run the application

setlocal enabledelayedexpansion

cls
echo.
echo ============================================================
echo   Exam Predictor - AI Question Paper Analyzer
echo ============================================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo Error: Virtual environment not found!
    echo Please run: python setup.py
    echo.
    pause
    exit /b 1
)

echo Choose an option:
echo.
echo 1. Run Streamlit App (Frontend)
echo 2. Run FastAPI Server (Backend)
echo 3. Run Test Script
echo 4. Run Complete Setup
echo 5. Open Project Folder
echo 6. Exit
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" (
    echo.
    echo Starting Streamlit app...
    call venv\Scripts\activate.bat
    streamlit run app.py
) else if "%choice%"=="2" (
    echo.
    echo Starting FastAPI server...
    echo Server will run at: http://localhost:8000
    echo API Docs: http://localhost:8000/docs
    echo.
    call venv\Scripts\activate.bat
    python backend.py
) else if "%choice%"=="3" (
    echo.
    echo Running test script...
    call venv\Scripts\activate.bat
    python test_generator.py
    echo.
    pause
) else if "%choice%"=="4" (
    echo.
    echo Running setup...
    python setup.py
) else if "%choice%"=="5" (
    echo.
    echo Opening project folder...
    start .
) else if "%choice%"=="6" (
    echo Goodbye!
    exit /b 0
) else (
    echo Invalid choice!
    pause
    goto :start
)

pause
