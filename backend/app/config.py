
from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]


# Data directories
RAW_DATA_DIR = BASE_DIR / "data" / "raw"

PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"


# Create directories if they don't exist
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)


# Application configuration
APP_NAME = "SpendSentry AI"

APP_VERSION = "1.0.0"

MAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 10 MB

ALLOWED_EXTENSION = ".csv"

ALLOWED_CONTENT_TYPES = {
    "text/csv",
    "application/csv",
    "application/vnd.ms-excel",
    "application/octet-stream"
}
