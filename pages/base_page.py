"""BasePage: reusable Selenium actions with explicit waits.

Every page object (LoginPage, InventoryPage, ...) inherits from this class.
A locator is a tuple like (By.ID, "user-name").
"""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config


class BasePage:
    def __init__(self, driver, timeout=config.EXPLICIT_WAIT):
        self.driver = driver
        self.timeout = timeout

    # ---------- Internal wait helper ----------
    def _wait_until(self, condition, description, timeout=None):
        """Wait for a condition; raise a clear error if it never happens."""
        wait_time = timeout if timeout is not None else self.timeout
        try:
            return WebDriverWait(self.driver, wait_time).until(condition)
        except TimeoutException:
            raise TimeoutException(
                f"Timed out after {wait_time}s waiting for: {description}. "
                f"Current URL: {self.driver.current_url}"
            ) from None

    # ---------- Navigation ----------
    def open(self, url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def get_title(self):
        return self.driver.title

    def back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()

    def wait_for_url_contains(self, text, timeout=None):
        return self._wait_until(
            EC.url_contains(text), f"URL to contain '{text}'", timeout
        )

    # ---------- Finding elements ----------
    def find(self, locator, timeout=None):
        """Return one element once it is visible."""
        return self._wait_until(
            EC.visibility_of_element_located(locator),
            f"element {locator} to be visible", timeout,
        )

    def find_all(self, locator, timeout=None):
        """Return a list of elements once at least one is visible."""
        return self._wait_until(
            EC.visibility_of_all_elements_located(locator),
            f"elements {locator} to be visible", timeout,
        )

    def find_all_or_empty(self, locator, timeout=2):
        """Like find_all, but returns [] instead of raising when nothing appears."""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_all_elements_located(locator)
            )
        except TimeoutException:
            return []

    @staticmethod
    def product_button(product_name):
        """Locator for the Add/Remove button inside the card named product_name."""
        return (
            By.XPATH,
            "//div[@data-test='inventory-item']"
            f"[.//div[@data-test='inventory-item-name'][normalize-space()='{product_name}']]"
            "//button",
        )

    # ---------- Interacting ----------
    def click(self, locator, timeout=None):
        element = self._wait_until(
            EC.element_to_be_clickable(locator),
            f"element {locator} to be clickable", timeout,
        )
        element.click()

    def type_text(self, locator, text, timeout=None):
        element = self.find(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator, timeout=None):
        return self.find(locator, timeout).text

    def get_attribute(self, locator, attribute, timeout=None):
        return self.find(locator, timeout).get_attribute(attribute)

    # ---------- Checking state (never raises) ----------
    def is_displayed(self, locator, timeout=2):
        """True if the element becomes visible within the timeout, else False."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    # ---------- Side menu (available on every page after login) ----------
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def open_menu(self):
        self.click(self.MENU_BUTTON)

    def logout(self):
        self.open_menu()
        self.click(self.LOGOUT_LINK)