@echo off
title Lottery Analysis Dashboard
echo ================================================
echo    Lottery Analysis Dashboard Launcher
echo ================================================
echo.

cd /d "%~dp0"

echo Starting Dashboard...
echo The dashboard will open in your default browser.
echo.
echo To stop: Close this window or press Ctrl+C
echo ================================================
echo.

streamlit run lottery_dashboard.py --server.headless=true --browser.gatherUsageStats=false

pause

