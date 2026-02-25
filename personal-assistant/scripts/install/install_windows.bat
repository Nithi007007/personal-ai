@echo off
REM Personal AI Assistant - Windows Installation Script
REM This script installs all necessary dependencies and sets up the environment

echo ========================================
echo 🤖 Personal AI Assistant - Installer
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
python --version

REM Check if pip is available
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip is not available
    pause
    exit /b 1
)

echo ✅ pip found
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment created
echo.

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment activated
echo.

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install core dependencies
echo 📦 Installing core dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install core dependencies
    pause
    exit /b 1
)

echo ✅ Core dependencies installed
echo.

REM Create necessary directories
echo 📁 Creating directory structure...
mkdir data 2>nul
mkdir logs 2>nul
mkdir models 2>nul
mkdir temp 2>nul
mkdir config\database 2>nul
mkdir config\services 2>nul

echo ✅ Directory structure created
echo.

REM Create .env file if it doesn't exist
if not exist .env (
    echo 📄 Creating .env configuration file...
    echo # Personal AI Assistant Configuration > .env
    echo. >> .env
    echo # Server Settings >> .env
    echo HOST=localhost >> .env
    echo PORT=8000 >> .env
    echo DEBUG=true >> .env
    echo. >> .env
    echo # Database >> .env
    echo DATABASE_URL=sqlite:///./data/assistant.db >> .env
    echo REDIS_URL=redis://localhost:6379 >> .env
    echo. >> .env
    echo # Security >> .env
    echo SECRET_KEY=your_secret_key_here_change_this >> .env
    echo JWT_SECRET=your_jwt_secret_here_change_this >> .env
    echo. >> .env
    echo # API Keys >> .env
    echo # OPENAI_API_KEY=your_openai_key_here >> .env
    echo # HUGGINGFACE_TOKEN=your_hf_token_here >> .env
    echo. >> .env
    echo ✅ .env file created - please update with your API keys
    echo.
)

REM Run database migrations
echo 🗄️  Setting up database...
if exist "alembic" (
    alembic upgrade head
    echo ✅ Database migrations completed
) else (
    echo ℹ️  Alembic not found - database will be created on first run
)

echo.
echo ========================================
echo 🎉 Installation Complete!
echo ========================================
echo.
echo To start the assistant:
echo   1. Activate virtual environment: venv\Scripts\activate.bat
echo   2. Run: python src\main.py
echo   3. Open browser to: http://localhost:8000
echo.
echo For optional features, install additional packages:
echo   pip install torch transformers  # For AI/ML features
echo   pip install openai-whisper librosa  # For voice processing
echo   pip install paho-mqtt  # For IoT features
echo   pip install selenium beautifulsoup4  # For web automation
echo.
echo Configuration file: .env
echo Documentation: README.md
echo.
pause