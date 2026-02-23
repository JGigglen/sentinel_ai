@echo off
setlocal
title Sentinel-AI: Day 1 Setup
echo [1/3] Detecting Python...
py --version >nul 2>&1 || (echo ERROR: Install Python! && pause && exit /b)
echo [2/3] Creating .venv...
py -m venv .venv
echo [3/3] Installing libraries...
.venv\Scripts\python.exe -m pip install google-genai plyer python-dotenv
echo DONE!
pause
