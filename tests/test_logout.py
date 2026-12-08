"""Module 6 - Logout and Access Control (TC-ORD-004, 005, 007, 008)."""
import pytest

from config import config
from pages.login_page import LoginPage

pytestmark = pytest.mark.completion

MSG = config.MESSAGES


@pytest.mark.functional
def test_tc_ord_004_logout_returns_to_login(inventory_page):
    inventory_page.logout()
    login_page = LoginPage(inventory_page.driver)
    assert login_page.is_login_form_displayed(), "Login form was not shown after logout"
    assert login_page.get_current_url() == config.BASE_URL


@pytest.mark.negative
@pytest.mark.regression
def test_tc_ord_005_inventory_access_denied_after_logout(inventory_page):
    inventory_page.logout()
    login_page = LoginPage(inventory_page.driver)
    login_page.open(config.INVENTORY_URL)
    assert login_page.is_error_displayed(), "No access-denied message shown"
    assert login_page.get_error_message() == MSG["login_access_denied"]
    assert login_page.get_current_url() == config.BASE_URL


@pytest.mark.negative
@pytest.mark.regression
def test_tc_ord_007_browser_back_after_logout_does_not_show_inventory(inventory_page):
    inventory_page.logout()
    inventory_page.back()
    assert not inventory_page.is_loaded(), "Inventory is visible after logout using Back"


@pytest.mark.functional
def test_tc_ord_008_logout_from_order_complete_page(completed_order):
    completed_order.logout()
    login_page = LoginPage(completed_order.driver)
    assert login_page.is_login_form_displayed(), "Login form was not shown after logout"