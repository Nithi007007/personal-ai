#!/bin/bash

# Personal AI Assistant - Linux/Mac Installation Script
# This script installs all necessary dependencies and sets up the environment

echo "========================================"
echo "🤖 Personal AI Assistant - Installer"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "✅ Python found"
python3 --version

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not available"
    exit 1
fi

echo "✅ pip3 found"
echo

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

echo "✅ Virtual environment created"
echo

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "❌ Failed to activate virtual environment"
    exit 1
fi

echo "✅ Virtual environment activated"
echo

# Upgrade pip
echo "⬆️  Upgrading pip..."
python3 -m pip install --upgrade pip
echo

# Install core dependencies
echo "📦 Installing core dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ Failed to install core dependencies"
    exit 1
fi

echo "✅ Core dependencies installed"
echo

# Create necessary directories
echo "📁 Creating directory structure..."
mkdir -p data logs models temp config/database config/services
echo "✅ Directory structure created"
echo

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📄 Creating .env configuration file..."
    cat > .env << EOF
# Personal AI Assistant Configuration

# Server Settings
HOST=localhost
PORT=8000
DEBUG=true

# Database
DATABASE_URL=sqlite:///./data/assistant.db
REDIS_URL=redis://localhost:6379

# Security
SECRET_KEY=your_secret_key_here_change_this
JWT_SECRET=your_jwt_secret_here_change_this

# API Keys
# OPENAI_API_KEY=your_openai_key_here
# HUGGINGFACE_TOKEN=your_hf_token_here

EOF
    echo "✅ .env file created - please update with your API keys"
    echo
fi

# Run database migrations
echo "🗄️  Setting up database..."
if command -v alembic &> /dev/null; then
    alembic upgrade head
    echo "✅ Database migrations completed"
else
    echo "ℹ️  Alembic not found - database will be created on first run"
fi

echo
echo "========================================"
echo "🎉 Installation Complete!"
echo "========================================"
echo
echo "To start the assistant:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run: python src/main.py"
echo "  3. Open browser to: http://localhost:8000"
echo
echo "For optional features, install additional packages:"
echo "  pip install torch transformers  # For AI/ML features"
echo "  pip install openai-whisper librosa  # For voice processing"
echo "  pip install paho-mqtt  # For IoT features"
echo "  pip install selenium beautifulsoup4  # For web automation"
echo
echo "Configuration file: .env"
echo "Documentation: README.md"
echo