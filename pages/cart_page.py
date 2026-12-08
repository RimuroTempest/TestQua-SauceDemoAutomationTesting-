"""CartPage: page object for the shopping cart screen."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    # ---------- Locators ----------
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ITEM_QUANTITIES = (By.CSS_SELECTOR, "[data-test='item-quantity']")
    CONTINUE_SHOPPING_BUTTON = (By.CSS_SELECTOR, "[data-test='continue-shopping']")
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "[data-test='checkout']")

    # ---------- Reading state ----------
    def get_title_text(self):
        return self.get_text(self.TITLE)

    def is_loaded(self):
        return self.is_displayed(self.TITLE) and self.get_title_text() == "Your Cart"

    def get_item_names(self):
        return [e.text for e in self.find_all_or_empty(self.ITEM_NAMES)]

    def get_item_prices(self):
        return [
            float(e.text.replace("$", ""))
            for e in self.find_all_or_empty(self.ITEM_PRICES)
        ]

    def get_item_quantities(self):
        return [e.text for e in self.find_all_or_empty(self.ITEM_QUANTITIES)]

    def get_item_count(self):
        return len(self.find_all_or_empty(self.ITEMS))

    def is_item_in_cart(self, product_name):
        return product_name in self.get_item_names()

    # ---------- Actions ----------
    def remove_item(self, product_name):
        self.click(self.product_button(product_name))

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)