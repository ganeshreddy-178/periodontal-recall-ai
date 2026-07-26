"""Screenshot utility for Selenium tests."""
import os
import time
from datetime import datetime
from config.settings import SCREENSHOTS_DIR


def take_screenshot(driver, name: str) -> str:
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = name.replace(" ", "_").replace("/", "_")
    path = os.path.join(SCREENSHOTS_DIR, f"{safe}_{ts}.png")
    try:
        driver.save_screenshot(path)
    except Exception:
        pass
    return path


def take_failure_screenshot(driver, test_id: str, test_name: str) -> str:
    name = f"FAIL_{test_id}_{test_name}"
    return take_screenshot(driver, name)
