@echo off
echo Drug-Drug Interaction Checker - CLI
echo.
if "%1"=="" (
    echo Usage: run_cli.bat "Drug1,Drug2,Drug3"
    echo Example: run_cli.bat "Aspirin,Warfarin,Ibuprofen"
    pause
    exit /b
)
python cli.py --meds %1
pause
