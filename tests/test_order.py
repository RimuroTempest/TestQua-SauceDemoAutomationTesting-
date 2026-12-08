"""Module 6 - Order Completion (TC-ORD-001, 002, 003, 006)."""
import pytest

from config import config
from pages.cart_page import CartPage

pytestmark = pytest.mark.completion

MSG = config.MESSAGES


@pytest.mark.functional
@pytest.mark.smoke
def test_tc_ord_001_complete_successful_transaction(overview_page):
    overview_page.finish()
    assert overview_page.is_order_complete(), "Confirmation page was not displayed"


@pytest.mark.ui
@pytest.mark.data_validation
def test_tc_ord_002_success_message(completed_order):
    assert completed_order.get_complete_header() == MSG["ord_header"]
    assert completed_order.get_complete_text() == MSG["ord_text"]


@pytest.mark.functional
def test_tc_ord_003_back_home_returns_to_inventory(completed_order, inventory_page):
    completed_order.back_to_products()
    assert inventory_page.is_loaded(), "Did not return to the inventory page"


@pytest.mark.functional
@pytest.mark.regression
def test_tc_ord_006_cart_is_empty_after_order(completed_order, inventory_page):
    completed_order.back_to_products()
    assert inventory_page.get_cart_count() == 0, "Cart badge still shows items"
    inventory_page.open_cart()
    assert CartPage(inventory_page.driver).get_item_count() == 0, "Cart still has items"