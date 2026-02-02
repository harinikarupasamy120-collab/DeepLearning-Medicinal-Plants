@echo off
REM PlantMed - Automated Setup Script for Windows
REM This script will set up the PlantMed application after cloning

echo PlantMed - Setting up AI Medicinal Plant Identifier...
echo ==================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed. Please install Python 3.7+ and try again.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python found
python --version

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not installed. Please install pip and try again.
    pause
    exit /b 1
)

echo [OK] pip found

REM Create virtual environment
echo [SETUP] Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo [OK] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo [INSTALL] Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo [ERROR] Error installing dependencies. Please check your internet connection and try again.
    pause
    exit /b 1
)

echo [OK] Dependencies installed successfully

REM Create .env file from .env.example
if not exist .env (
    echo [SETUP] Creating .env file for local development...
    copy .env.example .env
    echo [OK] .env file created from .env.example
) else (
    echo [SKIP] .env file already exists, skipping creation
)

REM Create Streamlit secrets template
if not exist .streamlit\secrets.toml (
    echo [SETUP] Creating Streamlit secrets template...
    if not exist .streamlit mkdir .streamlit
    copy ".streamlit\secrets.toml.example" ".streamlit\secrets.toml"
    echo [OK] Streamlit secrets template created
) else (
    echo [SKIP] Streamlit secrets file already exists
)

echo.
echo [SUCCESS] Setup completed successfully!
echo ==================================================
echo.
echo Next steps:
echo.
echo FOR LOCAL DEVELOPMENT:
echo 1. Edit the .env file and add your Google Gemini API key
echo    Get your API key from: https://makersuite.google.com/app/apikey
echo.
echo FOR STREAMLIT CLOUD DEPLOYMENT:
echo 1. Add GENAI_API_KEY to your Streamlit Cloud secrets
echo    Or edit .streamlit/secrets.toml for local testing
echo.
echo TO RUN THE APP:
echo 2. Activate the virtual environment: venv\Scripts\activate
echo 3. Run the application: streamlit run app.py
echo 4. Open your browser and go to: http://localhost:8501
echo.
echo Starting the application now...
echo.

REM Check if API key is configured
findstr /C:"your_gemini_api_key_here" .env >nul
if not errorlevel 1 (
    echo [WARNING] Please configure your API key in .env file first!
    echo Edit .env and replace 'your_gemini_api_key_here' with your actual API key
    echo Then run: streamlit run app.py
    pause
    exit /b 0
)

REM Run the Streamlit app
echo [LAUNCH] Starting PlantMed application...
streamlit run app.py
echo Happy plant identifying!
pause