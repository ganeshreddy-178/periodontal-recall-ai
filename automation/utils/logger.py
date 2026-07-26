"""Logging utility."""
import os
import logging
from datetime import datetime
from config.settings import LOGS_DIR

os.makedirs(LOGS_DIR, exist_ok=True)
ts = datetime.now().strftime("%Y%m%d_%H%M%S")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(LOGS_DIR, f"test_run_{ts}.log")),
        logging.StreamHandler(),
    ]
)

def get_logger(name: str = "selenium") -> logging.Logger:
    return logging.getLogger(name)
