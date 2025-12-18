@echo off
echo ================================================
echo    Building Dashboard EXE
echo ================================================
echo.

REM Install PyInstaller if not installed
pip install pyinstaller

echo.
echo Building executable...
echo.

pyinstaller --onefile --console --name "LotteryDashboard" --icon=NONE run_dashboard.py

echo.
echo ================================================
echo Build complete!
echo The EXE file is located in: dist\LotteryDashboard.exe
echo.
echo IMPORTANT: Copy these files to the same folder as the EXE:
echo   - lottery_dashboard.py
echo   - Lottery_Sets_Matches.xlsx
echo   - SETS data.xlsx
echo   - Lotto Results till 03-12-2025.xlsx
echo ================================================
pause

