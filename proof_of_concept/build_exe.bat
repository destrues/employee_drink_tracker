@echo off
echo ========================================
echo Building Employee Drink Tracker EXE
echo ========================================
echo.

cd /d "%~dp0"

echo Cleaning previous builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist *.spec del /q *.spec

echo.
echo Building executable with PyInstaller...
python -m PyInstaller --onefile --windowed --name "EmployeeDrinkTracker" --icon=NONE main.py

echo.
if exist "dist\EmployeeDrinkTracker.exe" (
    echo ========================================
    echo BUILD SUCCESSFUL!
    echo ========================================
    echo.
    echo Executable created at:
    echo %~dp0dist\EmployeeDrinkTracker.exe
    echo.
    echo File size:
    for %%A in ("dist\EmployeeDrinkTracker.exe") do echo %%~zA bytes
    echo.
    echo You can now distribute this .exe file!
    echo No Python installation required for end users.
    echo.
) else (
    echo ========================================
    echo BUILD FAILED!
    echo ========================================
    echo Check the output above for errors.
)

echo.
pause
