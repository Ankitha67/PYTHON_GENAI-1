
import logging
from pathlib import Path


# Project directories
BASE_DIR = Path(__file__).resolve().parent

SAMPLE_DIR = BASE_DIR / "sample_files"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"

# Create folders if they don't exist
REPORT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# Logging configuration
LOG_FILE = LOG_DIR / "analyzer.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("CodeQualityAnalyzer")
