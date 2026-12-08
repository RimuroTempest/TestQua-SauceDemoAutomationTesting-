"""Module 1 - Login and Authentication (TC-LOGIN-001 to TC-LOGIN-012)."""
import pytest

from config import config
from pages.login_page import LoginPage

pytestmark = pytest.mark.login

USER = config.USERS["standard"]
PASSWORD = config.PASSWORD
MSG = config.MESSAGES


@pytest.fixture
def login_page(driver):
    """A LoginPage with the login screen already open."""
    return LoginPage(driver).load()


def assert_login_rejected(page, expected_message):
    """Shared check: an error with the expected text is shown and we did not log in."""
    assert page.is_error_displayed(), "Expected an error message, but none was shown"
    assert page.get_error_message() == expected_message
    assert "inventory" not in page.get_current_url(), "User reached inventory unexpectedly"


@pytest.mark.positive
@pytest.mark.smoke
def test_tc_login_001_valid_credentials(login_page):
    login_page.login(USER, PASSWORD)
    login_page.wait_for_url_contains("inventory")
    assert "inventory.html" in login_page.get_current_url()


@pytest.mark.negative
@pytest.mark.parametrize(
    "username, expected",
    [
        ("wrong_user", MSG["login_no_match"]),
        ("12345", MSG["login_no_match"]),
        ("!@#$%", MSG["login_no_match"]),
    ],
    ids=["unknown-name", "numeric", "special-chars"],
)
def test_tc_login_002_invalid_username(login_page, username, expected):
    login_page.login(username, PASSWORD)
    assert_login_rejected(login_page, expected)


@pytest.mark.negative
@pytest.mark.parametrize(
    "password, expected",
    [
        ("wrong_password", MSG["login_no_match"]),
        ("secret_sauce1", MSG["login_no_match"]),
    ],
    ids=["wrong-password", "near-miss"],
)
def test_tc_login_003_invalid_password(login_page, password, expected):
    login_page.login(USER, password)
    assert_login_rejected(login_page, expected)


@pytest.mark.negative
@pytest.mark.boundary
def test_tc_login_004_empty_username(login_page):
    login_page.login("", PASSWORD)
    assert_login_rejected(login_page, MSG["login_username_required"])


@pytest.mark.negative
@pytest.mark.boundary
def test_tc_login_005_empty_password(login_page):
    login_page.login(USER, "")
    assert_login_rejected(login_page, MSG["login_password_required"])


@pytest.mark.negative
def test_tc_login_006_locked_out_user(login_page):
    login_page.login(config.USERS["locked_out"], PASSWORD)
    assert_login_rejected(login_page, MSG["login_locked_out"])


@pytest.mark.negative
@pytest.mark.boundary
def test_tc_login_007_both_fields_empty(login_page):
    login_page.login("", "")
    assert_login_rejected(login_page, MSG["login_username_required"])


@pytest.mark.boundary
@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("STANDARD_USER", PASSWORD, MSG["login_no_match"]),
        (USER, "SECRET_SAUCE", MSG["login_no_match"]),
        (" standard_user", PASSWORD, MSG["login_no_match"]),
        ("standard_user ", PASSWORD, MSG["login_no_match"]),
    ],
    ids=["uppercase-username", "uppercase-password", "leading-space", "trailing-space"],
)
def test_tc_login_008_case_and_whitespace_sensitivity(login_page, username, password, expected):
    login_page.login(username, password)
    assert_login_rejected(login_page, expected)


@pytest.mark.ui
def test_tc_login_009_form_elements_and_masked_password(login_page):
    assert login_page.are_form_elements_displayed(), "Login form element missing"
    assert login_page.get_password_field_type() == "password", "Password is not masked"


@pytest.mark.functional
@pytest.mark.ui
def test_tc_login_010_error_banner_can_be_dismissed(login_page):
    login_page.login("", "")
    assert login_page.is_error_displayed(), "Precondition failed: no error banner"
    login_page.dismiss_error()
    assert not login_page.is_error_displayed(), "Error banner is still visible"


@pytest.mark.negative
@pytest.mark.regression
def test_tc_login_011_direct_access_without_login(login_page):
    login_page.open(config.INVENTORY_URL)
    assert login_page.is_error_displayed(), "No access-denied message shown"
    assert login_page.get_error_message() == MSG["login_access_denied"]
    assert login_page.get_current_url() == config.BASE_URL


@pytest.mark.positive
@pytest.mark.observation
@pytest.mark.parametrize("account", ["problem", "performance_glitch", "error", "visual"])
def test_tc_login_012_special_accounts_can_log_in(login_page, account):
    login_page.login(config.USERS[account], PASSWORD)
    login_page.wait_for_url_contains("inventory", timeout=config.SLOW_USER_WAIT)
    assert "inventory.html" in login_page.get_current_url()