# Personal AI Assistant - Documentation

## Table of Contents
1. [Getting Started](#getting-started)
2. [API Documentation](#api-documentation)
3. [Configuration](#configuration)
4. [Development Guide](#development-guide)
5. [Deployment](#deployment)

## Getting Started

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git (for cloning the repository)

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/personal-assistant.git
cd personal-assistant
```

2. **Run the installation script:**
```bash
# Windows
scripts\install_windows.bat

# Linux/Mac
chmod +x scripts/install_linux.sh
./scripts/install_linux.sh
```

3. **Start the application:**
```bash
# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate.bat  # Windows

# Run the application
python src/main.py
```

4. **Access the dashboard:**
Open your browser to `http://localhost:8000`

## API Documentation

The API is built with FastAPI and provides automatic interactive documentation.

### Endpoints

#### GET `/`
Root endpoint returning system information.

**Response:**
```json
{
  "message": "Welcome to Personal AI Assistant",
  "version": "1.0.0",
  "timestamp": "2024-01-01T12:00:00",
  "status": "online"
}
```

#### GET `/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00",
  "components": {
    "api": "online",
    "core": "ready"
  }
}
```

#### GET `/api/v1/status`
System status information.

**Response:**
```json
{
  "status": "operational",
  "timestamp": "2024-01-01T12:00:00",
  "features": {
    "llm_infrastructure": "ready",
    "voice_processing": "ready",
    "data_storage": "ready",
    "smart_home": "ready",
    "security": "enabled",
    "api_layer": "online"
  }
}
```

#### GET `/api/v1/components`
List all system components.

**Response:**
```json
{
  "components": [
    {
      "name": "LLM Infrastructure",
      "status": "ready",
      "description": "Local language models with Ollama"
    }
  ],
  "total": 6,
  "timestamp": "2024-01-01T12:00:00"
}
```

#### POST `/api/v1/chat`
Chat with the assistant.

**Request:**
```json
{
  "message": "Hello, how are you?",
  "session_id": "optional_session_id"
}
```

**Response:**
```json
{
  "response": "Hello! How can I help you today?",
  "timestamp": "2024-01-01T12:00:00",
  "status": "success"
}
```

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Server Configuration
HOST=localhost
PORT=8000
DEBUG=true

# Database
DATABASE_URL=sqlite:///./data/assistant.db
REDIS_URL=redis://localhost:6379

# Security
SECRET_KEY=your_secret_key_here
JWT_SECRET=your_jwt_secret_here

# API Keys
OPENAI_API_KEY=your_openai_key_here
HUGGINGFACE_TOKEN=your_hf_token_here
```

### Configuration Files

Configuration files are located in the `config/` directory:
- `config/database/` - Database schemas and migrations
- `config/services/` - Service-specific configurations

## Development Guide

### Project Structure
```
personal-assistant/
├── src/                 # Source code
│   └── main.py         # Main application
├── config/             # Configuration files
├── scripts/            # Installation scripts
├── tests/              # Test suite
├── docs/               # Documentation
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker configuration
└── docker-compose.yml  # Docker Compose setup
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_api.py
```

### Code Style

This project uses:
- Black for code formatting
- Flake8 for linting
- Pydantic for data validation

### Adding New Features

1. Create feature in `src/modules/`
2. Add API endpoints in `src/api/`
3. Update tests in `tests/`
4. Update documentation

## Deployment

### Docker Deployment

```bash
# Build and start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production Deployment

For production deployment:
1. Set `DEBUG=false` in environment
2. Use a production database (PostgreSQL)
3. Configure proper SSL certificates
4. Set up reverse proxy (nginx)
5. Configure authentication and security

### Environment-Specific Configuration

Create environment-specific `.env` files:
- `.env.development` - Development settings
- `.env.production` - Production settings
- `.env.staging` - Staging settings

## Troubleshooting

### Common Issues

1. **Port already in use:**
   ```bash
   # Check what's using the port
   netstat -tulpn | grep :8000
   
   # Kill the process or change the port
   ```

2. **Database connection issues:**
   - Check database URL in `.env`
   - Ensure database service is running
   - Verify credentials

3. **Missing dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Permission errors:**
   - Ensure proper file permissions
   - Run installation scripts with appropriate privileges

### Getting Help

- Check the [GitHub Issues](https://github.com/yourusername/personal-assistant/issues)
- Review the logs in `logs/` directory
- Run the health check: `curl http://localhost:8000/health`