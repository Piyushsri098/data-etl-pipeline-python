"""Configuration settings for ETL pipeline."""

import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "databases"
LOGS_DIR = BASE_DIR / "logs"

# Database configuration
DATABASE_URL = f"sqlite:///{DB_DIR}/etl_pipeline.db"
DB_NAME = "etl_pipeline.db"
DB_PATH = DB_DIR / DB_NAME

# CSV configuration
CSV_INPUT_PATH = DATA_DIR / "input.csv"
CSV_ENCODING = "utf-8"

# Logging configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = LOGS_DIR / "etl_pipeline.log"

# ETL configuration
BATCH_SIZE = 1000
MAX_WORKERS = 4
