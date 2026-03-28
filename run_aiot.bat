@echo off
cd /d "%~dp0"
title AIoT System Launcher

echo ==============================================
echo        AIoT System Startup Dashboard
echo ==============================================
echo.

if not exist "venv" (
    echo [Setup] Virtual environment not found. Creating one...
    python -m venv venv
    echo [Setup] Installing requirements...
    .\venv\Scripts\python.exe -m pip install --upgrade pip
    .\venv\Scripts\python.exe -m pip install -r requirements.txt
    echo [Setup] Complete!
    echo.
) else (
    echo [Setup] Virtual environment detected. Skipping setup.
    echo.
)

echo [System] Starting Flask API Server (Wait for it)...
start "Flask API Server" cmd /c "title Flask API Server & echo Starting Flask API... & .\venv\Scripts\python.exe flask_app.py & pause"

:: Give it 2 seconds to ensure Flask is fully bound
timeout /t 2 > nul

echo [System] Starting ESP32 Simulator...
start "ESP32 Simulator" cmd /c "title ESP32 Simulator & echo Running ESP32 Simulation Script... & .\venv\Scripts\python.exe esp32_sim.py & pause"

echo [System] Starting Streamlit Dashboard...
start "Streamlit Dashboard" cmd /c "title Streamlit Dashboard & echo Running Streamlit... & .\venv\Scripts\streamlit.exe run streamlit_app.py --server.port 8501 & pause"

echo.
echo ==============================================
echo        All Services Started Successfully!
echo ==============================================
echo Note: Three command prompt windows were opened.
echo You can view the dashboard at: http://localhost:8501
echo.
pause
