"""Module 4 - Checkout Information (TC-CHK-001 to TC-CHK-006; 007-010 follow)."""
import pytest

from config import config
from pages.overview_page import OverviewPage

pytestmark = pytest.mark.checkout_info

INFO = config.CHECKOUT_INFO
MSG = config.MESSAGES


def assert_checkout_rejected(page, expected_message):
    """Shared check: the expected error is shown and we are still on the form."""
    assert page.is_error_displayed(), "Expected an error message, but none was shown"
    assert page.get_error_message() == expected_message
    assert "checkout-step-one" in page.get_current_url(), "Left the form despite the error"


@pytest.mark.positive
@pytest.mark.smoke
def test_tc_chk_001_valid_information(checkout_page):
    checkout_page.submit_info(**INFO)
    checkout_page.wait_for_url_contains("checkout-step-two")
    assert OverviewPage(checkout_page.driver).is_loaded()


@pytest.mark.negative
@pytest.mark.boundary
def test_tc_chk_002_empty_first_name(checkout_page):
    checkout_page.submit_info("", INFO["last_name"], INFO["postal_code"])
    assert_checkout_rejected(checkout_page, MSG["chk_first_name_required"])


@pytest.mark.negative
@pytest.mark.boundary
def test_tc_chk_003_empty_last_name(checkout_page):
    checkout_page.submit_info(INFO["first_name"], "", INFO["postal_code"])
    assert_checkout_rejected(checkout_page, MSG["chk_last_name_required"])


@pytest.mark.negative
@pytest.mark.boundary
def test_tc_chk_004_empty_postal_code(checkout_page):
    checkout_page.submit_info(INFO["first_name"], INFO["last_name"], "")
    assert_checkout_rejected(checkout_page, MSG["chk_postal_code_required"])


@pytest.mark.negative
def test_tc_chk_005_all_fields_empty(checkout_page):
    checkout_page.submit_info("", "", "")
    assert_checkout_rejected(checkout_page, MSG["chk_first_name_required"])


@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.parametrize("postal_code", ["12345", "00000"], ids=["five-digits", "leading-zeros"])
def test_tc_chk_006_numeric_postal_code_accepted(checkout_page, postal_code):
    checkout_page.submit_info(INFO["first_name"], INFO["last_name"], postal_code)
    checkout_page.wait_for_url_contains("checkout-step-two")
    assert OverviewPage(checkout_page.driver).is_loaded()