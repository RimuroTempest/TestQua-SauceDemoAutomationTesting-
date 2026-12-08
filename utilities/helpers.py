"""Small reusable helper functions."""
import base64
import re
from datetime import datetime

from config import config


def _safe_name(text):
    """Turn a test name into a safe file name (letters, digits, _ and -)."""
    return re.sub(r"[^A-Za-z0-9_-]+", "_", text).strip("_")


def take_screenshot(driver, test_name):
    """Save a PNG of the current browser view and return its path."""
    config.SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = config.SCREENSHOTS_DIR / f"{_safe_name(test_name)}_{timestamp}.png"
    driver.save_screenshot(str(path))
    return path


def file_to_base64(path):
    """Read a file and return its content as a base64 string."""
    return base64.b64encode(path.read_bytes()).decode("utf-8")