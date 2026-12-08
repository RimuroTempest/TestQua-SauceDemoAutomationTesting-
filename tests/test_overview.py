"""Module 5 - Checkout Overview (TC-OVR-001 to TC-OVR-008)."""
from decimal import ROUND_HALF_UP, Decimal

import pytest

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage

pytestmark = pytest.mark.overview

NAMES = [name for name, _ in config.PRODUCTS]
PRICES = dict(config.PRODUCTS)
MSG = config.MESSAGES
TAX_RATE = Decimal("0.08")

ITEM_SETS = {"one-item": NAMES[:1], "two-items": NAMES[:2], "all-six": NAMES}
ITEM_SET_PARAMS = dict(argvalues=list(ITEM_SETS.values()), ids=list(ITEM_SETS))


def money(value):
    """Exact decimal from a number, avoiding floating-point surprises."""
    return Decimal(str(value))


def expected_subtotal(products):
    return sum((money(PRICES[name]) for name in products), Decimal("0"))


def expected_tax(subtotal):
    return (subtotal * TAX_RATE).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def open_overview_with(inventory_page, *products):
    """Add products, go through the cart and checkout form, land on the overview."""
    driver = inventory_page.driver
    for product in products:
        inventory_page.add_to_cart(product)
    inventory_page.open_cart()
    CartPage(driver).checkout()
    CheckoutPage(driver).submit_info(**config.CHECKOUT_INFO)
    page = OverviewPage(driver)
    assert page.is_loaded(), "Setup failed: overview page did not load"
    return page


@pytest.mark.functional
@pytest.mark.parametrize("products", **ITEM_SET_PARAMS)
def test_tc_ovr_001_item_list(inventory_page, products):
    overview = open_overview_with(inventory_page, *products)
    assert overview.get_item_names() == products


@pytest.mark.data_validation
@pytest.mark.parametrize("products", **ITEM_SET_PARAMS)
def test_tc_ovr_002_item_total(inventory_page, products):
    overview = open_overview_with(inventory_page, *products)
    assert money(overview.get_item_total()) == expected_subtotal(products)


@pytest.mark.data_validation
@pytest.mark.parametrize("products", **ITEM_SET_PARAMS)
def test_tc_ovr_003_tax_calculation(inventory_page, products):
    overview = open_overview_with(inventory_page, *products)
    assert money(overview.get_tax()) == expected_tax(expected_subtotal(products))


@pytest.mark.data_validation
@pytest.mark.parametrize("products", **ITEM_SET_PARAMS)
def test_tc_ovr_004_final_total(inventory_page, products):
    overview = open_overview_with(inventory_page, *products)
    subtotal = expected_subtotal(products)
    assert money(overview.get_total()) == subtotal + expected_tax(subtotal)


@pytest.mark.functional
def test_tc_ovr_005_cancel_returns_to_inventory(inventory_page):
    overview = open_overview_with(inventory_page, NAMES[0])
    overview.cancel()
    assert inventory_page.is_loaded(), "Did not return to the inventory page"


@pytest.mark.functional
@pytest.mark.smoke
def test_tc_ovr_006_finish_completes_order(inventory_page):
    overview = open_overview_with(inventory_page, NAMES[0])
    overview.finish()
    assert overview.is_order_complete(), "Order complete screen was not shown"


@pytest.mark.ui
@pytest.mark.data_validation
def test_tc_ovr_007_payment_and_shipping_information(inventory_page):
    overview = open_overview_with(inventory_page, NAMES[0])
    assert overview.get_payment_info() == MSG["ovr_payment"]
    assert overview.get_shipping_info() == MSG["ovr_shipping"]


@pytest.mark.data_validation
def test_tc_ovr_008_prices_and_quantities_match_selection(inventory_page):
    overview = open_overview_with(inventory_page, *NAMES)
    assert overview.get_item_prices() == [PRICES[name] for name in NAMES]
    assert overview.get_item_quantities() == ["1"] * len(NAMES)