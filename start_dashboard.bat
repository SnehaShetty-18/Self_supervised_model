@echo off
title EcoVision AI - Satellite Environmental Analysis Platform
color 0b
echo ==============================================================================
echo   ECOVISION AI - SATELLITE ENVIRONMENTAL MONITORING PLATFORM
echo ==============================================================================
echo   Starting web application backend server...
echo.
cd /d "%~dp0\ml-engine"
python start_app.py
pause
