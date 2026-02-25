# 🤖 Personal AI Assistant

A comprehensive, modular AI assistant platform with voice processing, smart home integration, and extensible plugin architecture.

## 📋 What You'll Get

When you download this repository, you'll receive a complete personal assistant system that includes:
- A fully functional FastAPI web server
- Interactive web dashboard
- RESTful API endpoints
- Installation scripts for all platforms
- Comprehensive documentation
- Test suite for verification

## 🛠️ Complete Installation Guide

### Step 1: System Requirements

Before you begin, ensure you have:
- **Python 3.8 or higher** installed on your system
- **Git** for cloning the repository (optional but recommended)
- **At least 1GB free disk space**
- **Internet connection** for downloading dependencies

**Check your Python version:**
```bash
python --version
# or
python3 --version
```

If you don't have Python installed, download it from [python.org](https://python.org)

### Step 2: Download the Repository

**Option A: Using Git (Recommended)**
```bash
# Open terminal/command prompt
# Navigate to where you want to install the assistant
cd C:\Users\YourUsername\Documents  # Windows example
# or
cd /home/yourusername/Documents     # Linux/Mac example

# Clone the repository
git clone https://github.com/yourusername/personal-assistant.git

cd personal-assistant
```

**Option B: Download ZIP File**
1. Go to the GitHub repository page
2. Click the green "Code" button
3. Select "Download ZIP"
4. Extract the ZIP file to your desired location
5. Open terminal/command prompt
6. Navigate to the extracted folder:
```bash
cd path\to\personal-assistant  # Windows
cd path/to/personal-assistant   # Linux/Mac
```

### Step 3: Run the Automated Installation

The repository includes platform-specific installation scripts that will:
- Create a virtual environment
- Install all required Python packages
- Set up configuration files
- Create necessary directories

**For Windows Users:**
```cmd
# Double-click the installation script
scripts\install_windows.bat

# OR run from command prompt
cd scripts\install
install_windows.bat
```

**For Linux/Mac Users:**
```bash
# Make the script executable
chmod +x scripts/install/install_linux.sh

# Run the installation script
./scripts/install/install_linux.sh
```

### Step 4: What Happens During Installation

The installation script will automatically:

1. **Verify Python Installation** ✅
   - Checks if Python 3.8+ is available
   - Verifies pip is working

2. **Create Virtual Environment** 📦
   - Creates isolated Python environment in `venv/` folder
   - Prevents conflicts with system packages

3. **Install Dependencies** ⬇️
   - Installs FastAPI, Uvicorn, and core packages
   - Sets up database libraries
   - Configures security packages

4. **Set Up Directory Structure** 📁
   - Creates `data/` for database files
   - Creates `logs/` for log files
   - Creates `models/` for AI models (if needed later)
   - Creates `temp/` for temporary files

5. **Configure Environment** ⚙️
   - Creates `.env` file with default settings
   - Sets up database configuration
   - Configures server settings

6. **Database Setup** 🗄️
   - Initializes SQLite database
   - Creates necessary tables

### Step 5: Start the Assistant

After installation completes, you need to activate the virtual environment and start the server.

**Windows:**
```cmd
# Activate virtual environment
venv\Scripts\activate.bat

# Start the assistant
python src\main.py
```

**Linux/Mac:**
```bash
# Activate virtual environment
source venv/bin/activate

# Start the assistant
python src/main.py
```

You should see output like:
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://localhost:8000 (Press CTRL+C to quit)
```

### Step 6: Access Your Assistant

Open your web browser and go to:
```
http://localhost:8000
```

You should see the Personal AI Assistant dashboard with:
- System status indicators
- Component health monitoring
- Interactive chat interface
- API testing tools

### Step 7: Test the Installation

**Test 1: Dashboard Functionality**
- Click the "Run API Test" button
- Verify all components show as "ready" or "online"

**Test 2: Chat Interface**
- Type "Hello" in the chat box
- Press Enter or click Send
- You should receive a response

**Test 3: API Endpoints**
Open a new terminal while the assistant is running:
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test status endpoint
curl http://localhost:8000/api/v1/status

# Test chat endpoint
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What time is it?"}'
```

### Step 8: Configuration (Optional)

The installation creates a `.env` file with default settings. You can customize:

```env
# Server Settings
HOST=localhost
PORT=8000
DEBUG=true

# Database
DATABASE_URL=sqlite:///./data/assistant.db
REDIS_URL=redis://localhost:6379

# Security (Change these for production)
SECRET_KEY=your_secret_key_here_change_this
JWT_SECRET=your_jwt_secret_here_change_this

# API Keys (Add these for advanced features)
# OPENAI_API_KEY=your_openai_key_here
# HUGGINGFACE_TOKEN=your_hf_token_here
```

### Step 9: Adding Advanced Features

The base installation includes core functionality. Add advanced features as needed:

```bash
# Activate virtual environment first
# Windows: venv\Scripts\activate.bat
# Linux/Mac: source venv/bin/activate

# AI/ML Capabilities
pip install torch transformers

# Voice Processing
pip install openai-whisper librosa pydub

# IoT Integration
pip install paho-mqtt

# Web Automation
pip install selenium beautifulsoup4 requests

# Advanced Data Processing
pip install pandas numpy scikit-learn
```

### Step 10: Troubleshooting Common Issues

**Issue: "python is not recognized"**
- Solution: Add Python to your system PATH
- Windows: Reinstall Python and check "Add to PATH" option

**Issue: Permission denied (Linux/Mac)**
- Solution: Make scripts executable
```bash
chmod +x scripts/install/install_linux.sh
chmod +x venv/bin/activate
```

**Issue: Port 8000 already in use**
- Solution: Change port in `.env` file or stop conflicting service
```bash
# Check what's using port 8000
netstat -ano | findstr :8000  # Windows
tcpdump -tulpn | grep :8000    # Linux/Mac
```

**Issue: Installation script fails**
- Solution: Manual installation
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows: venv\Scripts\activate.bat
# Linux/Mac: source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Create directories
mkdir data logs models temp

# Run the assistant
python src/main.py
```

## 🌟 Features

- **🧠 AI & Machine Learning**: Local LLM support with Ollama, OpenAI integration
- **🎤 Voice Processing**: Speech-to-text and text-to-speech capabilities
- **🏠 Smart Home**: IoT device control and automation
- **🔒 Security**: Built-in authentication and encryption
- **🔌 Plugin Architecture**: Extensible system for custom integrations
- **🌐 Web Interface**: Modern dashboard with real-time monitoring
- **📱 API Layer**: RESTful APIs for external integrations
- **📊 Data Storage**: Conversation history and task management

## 📁 Project Structure

```
personal-assistant/
├── 📄 README.md              # This file
├── 📄 requirements.txt       # Python dependencies
├── 📄 docker-compose.yml     # Docker configuration
├── 📄 Dockerfile             # Docker build file
├── 
├── 📁 src/                   # Source code
│   ├── main.py              # Main application entry point
│   ├── api/                 # API endpoints
│   ├── core/                # Core functionality
│   └── modules/             # Feature modules
│
├── 📁 config/               # Configuration files
│   ├── database/            # Database schemas
│   └── services/            # Service configurations
│
├── 📁 scripts/              # Installation and deployment scripts
│   ├── install_windows.bat  # Windows installer
│   ├── install_linux.sh     # Linux/Mac installer
│   └── deploy_docker.sh     # Docker deployment
│
├── 📁 docs/                 # Documentation
│   └── guides/              # User guides and tutorials
│
└── 📁 tests/                # Test suite
    ├── test_api.py          # API tests
    └── test_core.py         # Core functionality tests
```

## 🧪 Testing

Run the test suite to verify everything works:

```bash
# Activate virtual environment first
# Run all tests
pytest

# Run with detailed output
pytest -v

# Run specific test file
pytest tests/test_api.py
```

## 🐳 Docker Deployment (Alternative)

If you prefer Docker:

```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 📚 Documentation

- [API Documentation](http://localhost:8000/docs) - Interactive API docs
- [User Guide](docs/guides/user_guide.md) - Complete usage instructions
- [Development Guide](docs/guides/development.md) - Contributing guidelines
- [Deployment Guide](docs/guides/deployment.md) - Production deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/personal-assistant/issues)
- **Documentation**: [Project Wiki](https://github.com/yourusername/personal-assistant/wiki)
- **Community**: [Discord Server](https://discord.gg/your-server)

## 🎉 Features Roadmap

- [ ] Mobile app integration
- [ ] Advanced natural language processing
- [ ] Multi-language support
- [ ] Cloud synchronization
- [ ] Advanced automation rules
- [ ] Voice command customization
- [ ] Smart home device templates
- [ ] Analytics and insights dashboard

---

**Built with ❤️ using Python, FastAPI, and modern AI technologies**

## 📁 Project Structure

```
personal-assistant/
├── 📄 README.md              # This file
├── 📄 requirements.txt       # Python dependencies
├── 📄 docker-compose.yml     # Docker configuration
├── 📄 Dockerfile             # Docker build file
├── 
├── 📁 src/                   # Source code
│   ├── main.py              # Main application entry point
│   ├── api/                 # API endpoints
│   ├── core/                # Core functionality
│   └── modules/             # Feature modules
│
├── 📁 config/               # Configuration files
│   ├── database/            # Database schemas
│   └── services/            # Service configurations
│
├── 📁 scripts/              # Installation and deployment scripts
│   ├── install_windows.bat  # Windows installer
│   ├── install_linux.sh     # Linux/Mac installer
│   └── deploy_docker.sh     # Docker deployment
│
├── 📁 docs/                 # Documentation
│   └── guides/              # User guides and tutorials
│
└── 📁 tests/                # Test suite
    ├── test_api.py          # API tests
    └── test_core.py         # Core functionality tests
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# API Keys
OPENAI_API_KEY=your_openai_key_here
HUGGINGFACE_TOKEN=your_hf_token_here

# Database
DATABASE_URL=sqlite:///./data/assistant.db
REDIS_URL=redis://localhost:6379

# Server
HOST=localhost
PORT=8000
DEBUG=true

# Security
SECRET_KEY=your_secret_key_here
JWT_SECRET=your_jwt_secret_here
```

### Service Configuration

Modify files in the `config/` directory to customize:
- Database settings
- API endpoints
- IoT device configurations
- Voice processing parameters

## 🎯 Key Components

### 1. Core Assistant (`src/core/`)
- Main orchestration engine
- Plugin management system
- Event-driven architecture
- Configuration handling

### 2. API Layer (`src/api/`)
- RESTful endpoints
- Authentication system
- WebSocket support
- External API integrations

### 3. Modules (`src/modules/`)
- **Voice Processing**: Speech recognition and synthesis
- **Smart Home**: IoT device control
- **Data Storage**: Conversation and task management
- **Security**: Authentication and encryption
- **LLM Infrastructure**: Local and cloud AI models

### 4. Web Interface
- Dashboard with system metrics
- Real-time chat interface
- Plugin management
- Configuration editor
- Conversation history

## 📱 Usage Examples

### API Endpoints

```bash
# Health check
curl http://localhost:8000/health

# Chat with assistant
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, how are you?"}'

# Get system status
curl http://localhost:8000/api/v1/status
```

### Python Client

```python
import requests

# Chat with the assistant
response = requests.post(
    "http://localhost:8000/api/v1/chat",
    json={"message": "What's the weather today?"}
)
print(response.json())
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_api.py

# Run with coverage
pytest --cov=src tests/
```

## 🐳 Docker Deployment

```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 🔌 Plugin Development

Create custom plugins by extending the base plugin class:

```python
from src.core.plugin_base import BasePlugin

class MyCustomPlugin(BasePlugin):
    def __init__(self):
        super().__init__()
        self.name = "my_plugin"
        self.description = "My custom functionality"
    
    async def execute(self, action: str, parameters: dict):
        # Implement your plugin logic here
        return {"result": "Plugin executed successfully"}
```

## 📚 Documentation

- [API Documentation](http://localhost:8000/docs) - Interactive API docs
- [User Guide](docs/guides/user_guide.md) - Complete usage instructions
- [Development Guide](docs/guides/development.md) - Contributing guidelines
- [Deployment Guide](docs/guides/deployment.md) - Production deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/personal-assistant/issues)
- **Documentation**: [Project Wiki](https://github.com/yourusername/personal-assistant/wiki)
- **Community**: [Discord Server](https://discord.gg/your-server)

## 🎉 Features Roadmap

- [ ] Mobile app integration
- [ ] Advanced natural language processing
- [ ] Multi-language support
- [ ] Cloud synchronization
- [ ] Advanced automation rules
- [ ] Voice command customization
- [ ] Smart home device templates
- [ ] Analytics and insights dashboard

---

**Built with ❤️ using Python, FastAPI, and modern AI technologies**#   p e r s o n a l - a i  
 #   p e r s o n a l - a i  
 