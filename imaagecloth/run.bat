@echo off
REM Cloth Changer - Setup Script for Windows
REM Virtual Try-On Application

echo.
echo ╓════════════════════════════════════════╗
echo ║     Cloth Changer Setup Script        ║
echo ║      Windows Setup & Run             ║
echo ╚════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo ✓ Python found
python --version
echo.

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment activated
echo.

REM Install requirements
echo Installing Python packages from requirements.txt...
echo (This may take a few minutes...)
echo.
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ Failed to install requirements
    pause
    exit /b 1
)

echo.
echo ✓ All packages installed successfully
echo.

REM Create necessary directories
if not exist "images\clothes" mkdir images\clothes
if not exist "images\models" mkdir images\models
if not exist "output" mkdir output
if not exist "static" mkdir static

echo ✓ Directory structure ready
echo.

REM Show information
echo ╔════════════════════════════════════════╗
echo ║        Setup Complete!                ║
echo ╚════════════════════════════════════════╝
echo.
echo 📁 Project Structure:
echo.
echo images/clothes/     - Add cloth images here
echo images/models/      - Add model images here  
echo output/             - Output images will be saved here
echo.
echo 🚀 To run the application:
echo.
echo    Option 1: Run this script again (it will run the app)
echo    Option 2: Type: python app.py
echo    Option 3: Type: flask run
echo.
echo 🌐 After starting, open in browser:
echo    http://127.0.0.1:5000
echo.
pause

REM Run the Flask application
echo.
echo Starting Cloth Changer application...
echo.
echo 🚀 Server running at http://127.0.0.1:5000
echo.
echo Press CTRL+C to stop the server
echo.

python app.py

pause
