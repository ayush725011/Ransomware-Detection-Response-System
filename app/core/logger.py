from pathlib import Path
from loguru import logger

BASE_DIR = Path(__file__).resolve().parents[2]
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "rdrs.log"

logger.add(
    str(LOG_FILE),
    rotation="5 MB",
    retention="7 days",
    level="INFO",
    encoding="utf-8"
)


def get_logger():
    return logger
