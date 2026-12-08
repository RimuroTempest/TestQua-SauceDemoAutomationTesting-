"""OverviewPage: checkout step two (overview) and the order-complete screen."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    # ---------- Locators: overview ----------
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ITEM_QUANTITIES = (By.CSS_SELECTOR, "[data-test='item-quantity']")
    PAYMENT_INFO = (By.CSS_SELECTOR, "[data-test='payment-info-value']")
    SHIPPING_INFO = (By.CSS_SELECTOR, "[data-test='shipping-info-value']")
    SUBTOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX_LABEL = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='total-label']")
    FINISH_BUTTON = (By.CSS_SELECTOR, "[data-test='finish']")
    CANCEL_BUTTON = (By.CSS_SELECTOR, "[data-test='cancel']")

    # ---------- Locators: order complete ----------
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    COMPLETE_TEXT = (By.CSS_SELECTOR, "[data-test='complete-text']")
    BACK_HOME_BUTTON = (By.CSS_SELECTOR, "[data-test='back-to-products']")

    # ---------- Helper ----------
    @staticmethod
    def _money(text):
        """'Item total: $29.99' becomes 29.99."""
        return float(text.split("$")[1])

    # ---------- Overview: reading state ----------
    def get_title_text(self):
        return self.get_text(self.TITLE)

    def is_loaded(self):
        return self.is_displayed(self.TITLE) and self.get_title_text() == "Checkout: Overview"

    def get_item_names(self):
        return [e.text for e in self.find_all_or_empty(self.ITEM_NAMES)]

    def get_item_prices(self):
        return [self._money(e.text) for e in self.find_all_or_empty(self.ITEM_PRICES)]

    def get_item_quantities(self):
        return [e.text for e in self.find_all_or_empty(self.ITEM_QUANTITIES)]

    def get_payment_info(self):
        return self.get_text(self.PAYMENT_INFO)

    def get_shipping_info(self):
        return self.get_text(self.SHIPPING_INFO)

    def get_item_total(self):
        return self._money(self.get_text(self.SUBTOTAL_LABEL))

    def get_tax(self):
        return self._money(self.get_text(self.TAX_LABEL))

    def get_total(self):
        return self._money(self.get_text(self.TOTAL_LABEL))

    # ---------- Overview: actions ----------
    def finish(self):
        self.click(self.FINISH_BUTTON)

    def cancel(self):
        self.click(self.CANCEL_BUTTON)

    # ---------- Order complete ----------
    def is_order_complete(self):
        return self.is_displayed(self.COMPLETE_HEADER)

    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER)

    def get_complete_text(self):
        return self.get_text(self.COMPLETE_TEXT)

    def back_to_products(self):
        self.click(self.BACK_HOME_BUTTON)