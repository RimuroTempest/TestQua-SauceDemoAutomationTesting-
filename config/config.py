"""Central configuration for the SauceDemo automation framework."""
import os
from pathlib import Path

# ---------- Paths ----------
BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"

# ---------- Application under test ----------
BASE_URL = "https://www.saucedemo.com/"
INVENTORY_URL = BASE_URL + "inventory.html"

# ---------- Browser settings ----------
BROWSER = "chrome"
# Override from the terminal: set HEADLESS=true  (PowerShell: $env:HEADLESS="true")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
WINDOW_SIZE = (1920, 1080)

# ---------- Timeouts (seconds) ----------
EXPLICIT_WAIT = 10   # default WebDriverWait timeout
PAGE_LOAD_TIMEOUT = 30
SLOW_USER_WAIT = 20  # for performance_glitch_user

# ---------- Test accounts (public demo credentials) ----------
PASSWORD = "secret_sauce"
USERS = {
    "standard": "standard_user",
    "locked_out": "locked_out_user",
    "problem": "problem_user",
    "performance_glitch": "performance_glitch_user",
    "error": "error_user",
    "visual": "visual_user",
}

# ---------- Valid checkout data ----------
CHECKOUT_INFO = {
    "first_name": "Juan",
    "last_name": "Dela Cruz",
    "postal_code": "6000",
}

# ---------- Expected application messages (observed on the live site) ----------
MESSAGES = {
    "login_no_match": "Epic sadface: Username and password do not match any user in this service",
    "login_username_required": "Epic sadface: Username is required",
    "login_password_required": "Epic sadface: Password is required",
    "login_locked_out": "Epic sadface: Sorry, this user has been locked out.",
    "login_access_denied": "Epic sadface: You can only access '/inventory.html' when you are logged in.",
    "chk_first_name_required": "Error: First Name is required",
    "chk_last_name_required": "Error: Last Name is required",
    "chk_postal_code_required": "Error: Postal Code is required",
    "ovr_payment": "SauceCard #31337",
    "ovr_shipping": "Free Pony Express Delivery!",
    "ord_header": "Thank you for your order!",
    "ord_text": "Your order has been dispatched, and will arrive just as fast as the pony can get there!",
}

# ---------- Expected products in default order (observed on the live site) ----------
PRODUCTS = [
    ("Sauce Labs Backpack", 29.99),
    ("Sauce Labs Bike Light", 9.99),
    ("Sauce Labs Bolt T-Shirt", 15.99),
    ("Sauce Labs Fleece Jacket", 49.99),
    ("Sauce Labs Onesie", 7.99),
    ("Test.allTheThings() T-Shirt (Red)", 15.99),
]