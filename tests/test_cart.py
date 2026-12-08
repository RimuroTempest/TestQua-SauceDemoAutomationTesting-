"""Module 3 - Shopping Cart (TC-CART-001 to TC-CART-009)."""
import pytest

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

pytestmark = pytest.mark.cart

BACKPACK = config.PRODUCTS[0][0]
BIKE_LIGHT = config.PRODUCTS[1][0]
PRICES = dict(config.PRODUCTS)


def open_cart_with(inventory_page, *products):
    """Add the given products on the inventory page, then open the cart."""
    for product in products:
        inventory_page.add_to_cart(product)
    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver)
    assert cart.is_loaded(), "Setup failed: cart page did not load"
    return cart


@pytest.mark.functional
@pytest.mark.smoke
def test_tc_cart_001_open_shopping_cart(inventory_page):
    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver)
    assert cart.is_loaded()
    assert "cart" in cart.get_current_url()


@pytest.mark.functional
def test_tc_cart_002_selected_product_is_listed(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK)
    assert cart.get_item_names() == [BACKPACK]


@pytest.mark.data_validation
def test_tc_cart_003_product_price_is_correct(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK)
    assert cart.get_item_prices() == [PRICES[BACKPACK]]


@pytest.mark.positive
def test_tc_cart_004_remove_one_product(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK, BIKE_LIGHT)
    cart.remove_item(BIKE_LIGHT)
    assert cart.get_item_names() == [BACKPACK]


@pytest.mark.positive
@pytest.mark.boundary
def test_tc_cart_005_remove_all_products(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK, BIKE_LIGHT)
    cart.remove_item(BACKPACK)
    cart.remove_item(BIKE_LIGHT)
    assert cart.get_item_count() == 0
    assert cart.get_item_names() == []


@pytest.mark.functional
def test_tc_cart_006_continue_shopping(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK)
    cart.continue_shopping()
    assert inventory_page.is_loaded(), "Did not return to the inventory page"
    assert inventory_page.get_cart_count() == 1, "Cart contents were not kept"


@pytest.mark.functional
def test_tc_cart_007_proceed_to_checkout(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK)
    cart.checkout()
    assert CheckoutPage(inventory_page.driver).is_loaded()


@pytest.mark.data_validation
def test_tc_cart_008_product_quantities(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK, BIKE_LIGHT)
    assert cart.get_item_quantities() == ["1", "1"]


@pytest.mark.regression
def test_tc_cart_009_cart_persists_after_refresh(inventory_page):
    cart = open_cart_with(inventory_page, BACKPACK, BIKE_LIGHT)
    cart.refresh()
    assert cart.get_item_names() == [BACKPACK, BIKE_LIGHT]