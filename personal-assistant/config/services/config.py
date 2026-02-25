# Service Configuration

# API Services
API_TIMEOUT = 30
MAX_RETRIES = 3

# Voice Processing
VOICE_MODEL = "base"
VOICE_SAMPLE_RATE = 16000

# LLM Configuration
DEFAULT_MODEL = "gpt-3.5-turbo"
MAX_TOKENS = 2000
TEMPERATURE = 0.7

# Smart Home
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC_PREFIX = "assistant"

# Security
JWT_EXPIRATION_HOURS = 24
PASSWORD_MIN_LENGTH = 8