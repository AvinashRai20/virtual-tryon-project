"""
Cloth Changer - Configuration File
Virtual Try-On Application Settings
"""

import os

# ============================================
# APPLICATION SETTINGS
# ============================================

# Application Name
APP_NAME = "Cloth Changer - Virtual Try-On"
APP_VERSION = "1.0.0"

# Flask Settings
FLASK_ENV = "development"
DEBUG = True
SECRET_KEY = "your-secret-key-change-in-production"

# ============================================
# FILE UPLOAD SETTINGS
# ============================================

# Upload Folder Paths
UPLOAD_FOLDER = "images"
CLOTHES_FOLDER = os.path.join(UPLOAD_FOLDER, "clothes")
MODELS_FOLDER = os.path.join(UPLOAD_FOLDER, "models")
OUTPUT_FOLDER = "output"

# File Size Limits
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
MAX_FILE_SIZE_MB = 50

# Allowed Extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# ============================================
# IMAGE PROCESSING SETTINGS
# ============================================

# Standard Image Dimensions
CLOTH_WIDTH = 500
CLOTH_HEIGHT = 600
MODEL_WIDTH = 500
MODEL_HEIGHT = 600

# Cloth Positioning
CLOTH_START_PERCENTAGE = 0.15  # 15% from top
CLOTH_WIDTH_PERCENTAGE = 0.7   # 70% of model width (for shirt)
CLOTH_HEIGHT_PERCENTAGE = 0.5  # 50% of model height (for full torso)

# Blending Settings
BLEND_ALPHA = 0.65  # 0-1, higher = more cloth visible
BLUR_KERNEL = (5, 5)  # Gaussian blur kernel size

# ============================================
# SERVER SETTINGS
# ============================================

# Flask Server
FLASK_HOST = "127.0.0.1"
FLASK_PORT = 5000
FLASK_DEBUG = True
THREADED = True

# CORS Settings
CORS_ORIGINS = "*"

# ============================================
# LOGGING SETTINGS
# ============================================

LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = "app.log"

# ============================================
# DATABASE SETTINGS (Future)
# ============================================

# DATABASE_URL = "sqlite:///clothchanger.db"
# SQLALCHEMY_TRACK_MODIFICATIONS = False

# ============================================
# SECURITY SETTINGS
# ============================================

# For Production:
# - Change SECRET_KEY to a strong random value
# - Set DEBUG = False
# - Add CSRF protection
# - Use HTTPS
# - Add authentication

# ============================================
# FUNCTIONS
# ============================================

def get_config():
    """Get all configuration as dictionary"""
    return {
        'app_name': APP_NAME,
        'app_version': APP_VERSION,
        'upload_folder': UPLOAD_FOLDER,
        'output_folder': OUTPUT_FOLDER,
        'max_file_size_mb': MAX_FILE_SIZE_MB,
        'allowed_extensions': ALLOWED_EXTENSIONS,
        'server_host': FLASK_HOST,
        'server_port': FLASK_PORT,
    }

if __name__ == "__main__":
    import json
    config = get_config()
    print(json.dumps(config, indent=2, ensure_ascii=False))
