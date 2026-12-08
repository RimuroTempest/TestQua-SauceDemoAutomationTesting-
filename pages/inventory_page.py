"""InventoryPage: page object for the products screen (after login)."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    # ---------- Locators ----------
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")

    # ---------- Sort option values (the <option value="..."> in the dropdown) ----------
    SORT_NAME_AZ = "az"
    SORT_NAME_ZA = "za"
    SORT_PRICE_LOW_HIGH = "lohi"
    SORT_PRICE_HIGH_LOW = "hilo"

    # ---------- Dynamic locator (XPath) ----------
    @staticmethod
    def _item_button(product_name):
        """The Add/Remove button inside the product card with this name."""
        return (
            By.XPATH,
            "//div[@data-test='inventory-item']"
            f"[.//div[@data-test='inventory-item-name'][normalize-space()='{product_name}']]"
            "//button",
        )

    # ---------- Reading state ----------
    def get_title_text(self):
        return self.get_text(self.TITLE)

    def is_loaded(self):
        return self.is_displayed(self.TITLE) and self.get_title_text() == "Products"

    def get_item_count(self):
        return len(self.find_all(self.ITEMS))

    def get_item_names(self):
        return [element.text for element in self.find_all(self.ITEM_NAMES)]

    def get_item_prices(self):
        """Prices as numbers, e.g. '$29.99' becomes 29.99."""
        return [
            float(element.text.replace("$", ""))
            for element in self.find_all(self.ITEM_PRICES)
        ]

    def get_cart_count(self):
        """Number on the cart badge. The badge disappears when the cart is empty."""
        if self.is_displayed(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def get_button_text(self, product_name):
        return self.get_text(self._item_button(product_name))

    # ---------- Actions ----------
    def add_to_cart(self, product_name):
        self.click(self._item_button(product_name))

    def remove_from_cart(self, product_name):
        self.click(self._item_button(product_name))

    def open_cart(self):
        self.click(self.CART_LINK)

    def sort_by(self, option_value):
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option_value)