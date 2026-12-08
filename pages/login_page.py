"""LoginPage: page object for https://www.saucedemo.com/ (login screen)."""
from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    # ---------- Locators ----------
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE_BUTTON = (By.CSS_SELECTOR, "[data-test='error-button']")

    # ---------- Actions ----------
    def load(self):
        """Open the login page."""
        self.open(config.BASE_URL)
        return self

    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Fill in both fields and submit."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def dismiss_error(self):
        self.click(self.ERROR_CLOSE_BUTTON)

    # ---------- Reading state ----------
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self):
        return self.is_displayed(self.ERROR_MESSAGE)

    def is_login_form_displayed(self):
        return self.is_displayed(self.LOGIN_BUTTON)

    def are_form_elements_displayed(self):
        """True only if username, password and the login button are all visible."""
        return all(
            self.is_displayed(locator)
            for locator in (self.USERNAME_INPUT, self.PASSWORD_INPUT, self.LOGIN_BUTTON)
        )

    def get_password_field_type(self):
        """'password' means the typed characters are masked."""
        return self.get_attribute(self.PASSWORD_INPUT, "type")