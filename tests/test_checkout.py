"""Module 4 - Checkout Information (TC-CHK-001 to TC-CHK-010)."""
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


def assert_checkout_accepted(page):
    """Shared check: the form was accepted and the overview page opened."""
    page.wait_for_url_contains("checkout-step-two")
    assert OverviewPage(page.driver).is_loaded()


@pytest.mark.positive
@pytest.mark.smoke
def test_tc_chk_001_valid_information(checkout_page):
    checkout_page.submit_info(**INFO)
    assert_checkout_accepted(checkout_page)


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
    assert_checkout_accepted(checkout_page)


@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.parametrize(
    "first, last, postal, expected",
    [
        ("   ", INFO["last_name"], INFO["postal_code"], MSG["chk_first_name_required"]),
        ("   ", "   ", "   ", MSG["chk_first_name_required"]),
    ],
    ids=["whitespace-first-name", "whitespace-all-fields"],
)
def test_tc_chk_007_whitespace_only_input_is_rejected(checkout_page, first, last, postal, expected):
    checkout_page.submit_info(first, last, postal)
    assert_checkout_rejected(checkout_page, expected)


@pytest.mark.positive
@pytest.mark.boundary
def test_tc_chk_008_single_character_fields_accepted(checkout_page):
    checkout_page.submit_info("A", "B", "1")
    assert_checkout_accepted(checkout_page)


@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.parametrize("length", [100, 1000], ids=["100-chars", "1000-chars"])
def test_tc_chk_009_long_input_accepted(checkout_page, length):
    checkout_page.submit_info("A" * length, "B" * length, "1" * length)
    assert_checkout_accepted(checkout_page)


@pytest.mark.positive
@pytest.mark.parametrize(
    "first, last, postal",
    [
        ("O'Brien", "Dela Cruz-Santos", "6000"),
        ("Ñoño", "Peña", "6000"),
        ("Juan", "Dela Cruz", "ABC123"),
    ],
    ids=["apostrophe-hyphen", "non-ascii", "alphanumeric-postal"],
)
def test_tc_chk_010_real_world_input_accepted(checkout_page, first, last, postal):
    checkout_page.submit_info(first, last, postal)
    assert_checkout_accepted(checkout_page)