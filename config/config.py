from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Database configuration
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "weather_data.db"

# Logging configuration
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "pipeline.log"

# Reports configuration
REPORT_DIR = BASE_DIR / "reports"

# Weather tracking cities
CITIES = [
    "Jabalpur",
    "Bhopal",
    "Indore",
    "Delhi",
    "Mumbai"
]

SCHEDULE_INTERVAL = 3600

