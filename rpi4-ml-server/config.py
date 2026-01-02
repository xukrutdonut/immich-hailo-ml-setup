"""
🔧 Configuración del Servidor ML Immich con Hailo-8L NPU
"""
import os

# Configuración del servidor
SERVER_HOST = os.environ.get("ML_SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.environ.get("ML_SERVER_PORT", 3003))

# Configuración de Hailo NPU
HAILO_DEVICE_PATH = "/dev/hailo0"
HAILO_ENABLED = os.path.exists(HAILO_DEVICE_PATH)

# Configuración de modelos ML
MODELS_DIR = "/app/models"
USE_INSIGHTFACE = True
FACE_DETECTION_MODEL = "buffalo_l"  # InsightFace model

# Configuración de logging
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")
LOG_FILE = "/app/logs/ml_server.log"

# Configuración de performance
MAX_CONCURRENT_REQUESTS = 4
REQUEST_TIMEOUT = 30

# Feature flags
ENABLE_FACE_DETECTION = True
ENABLE_CLIP_EMBEDDING = True
ENABLE_DETAILED_LOGGING = True

# Configuración de Base de Datos (Immich)
DB_HOSTNAME = os.environ.get("DB_HOSTNAME", "192.168.0.193")
DB_PORT = int(os.environ.get("DB_PORT", 5432))
DB_USERNAME = os.environ.get("DB_USERNAME", "postgres")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "postgres")
DB_DATABASE_NAME = os.environ.get("DB_DATABASE_NAME", "immich")

# Connection string para PostgreSQL
DATABASE_URL = f"postgresql://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOSTNAME}:{DB_PORT}/{DB_DATABASE_NAME}"
