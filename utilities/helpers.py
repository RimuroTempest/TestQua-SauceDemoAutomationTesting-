"""Small reusable helper functions."""
import base64
import re
import uuid
from datetime import datetime

from config import config


def _safe_name(text):
    """Turn a test id into a safe, shortened file name."""
    return re.sub(r"[^A-Za-z0-9_-]+", "_", text).strip("_")[-100:]


def take_screenshot(driver, test_name):
    """Save a PNG of the current browser view and return its path.

    The name includes a timestamp and a short random suffix, so files never
    collide, even when tests run in parallel.
    """
    config.SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    unique = uuid.uuid4().hex[:6]
    path = config.SCREENSHOTS_DIR / f"{_safe_name(test_name)}_{timestamp}_{unique}.png"
    driver.save_screenshot(str(path))
    return path


def file_to_base64(path):
    """Read a file and return its content as a base64 string."""
    return base64.b64encode(path.read_bytes()).decode("utf-8")