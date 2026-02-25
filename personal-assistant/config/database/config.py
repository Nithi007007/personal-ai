# Database Configuration
# SQLite (default - no additional setup required)
DATABASE_URL = "sqlite:///./data/assistant.db"

# PostgreSQL (for production)
# DATABASE_URL = "postgresql://user:password@localhost:5432/assistant"

# Redis Configuration
REDIS_URL = "redis://localhost:6379/0"

# Model Storage
MODEL_PATH = "./models"
TEMP_PATH = "./temp"

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "./logs/assistant.log"