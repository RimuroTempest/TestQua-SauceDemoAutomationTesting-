"""Pytest fixtures and hooks shared by all tests."""
import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from utilities.helpers import file_to_base64, take_screenshot


def _build_chrome_options() -> Options:
    """Create Chrome options from the values in config.py."""
    options = Options()
    if config.HEADLESS:
        options.add_argument("--headless=new")
    width, height = config.WINDOW_SIZE
    options.add_argument(f"--window-size={width},{height}")
    options.add_argument("--disable-notifications")
    # Stop Chrome's password-save / data-breach popups from blocking clicks.
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    return options


@pytest.fixture
def driver():
    """Open a fresh Chrome browser for one test, then always close it."""
    browser = webdriver.Chrome(options=_build_chrome_options())
    try:
        browser.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def inventory_page(driver):
    """Standard user, already logged in and on the inventory page."""
    LoginPage(driver).load().login(config.USERS["standard"], config.PASSWORD)
    page = InventoryPage(driver)
    assert page.is_loaded(), "Setup failed: inventory page did not load"
    return page


@pytest.fixture
def checkout_page(inventory_page):
    """Logged in, one item in the cart, on the checkout information form."""
    inventory_page.add_to_cart(config.PRODUCTS[0][0])
    inventory_page.open_cart()
    CartPage(inventory_page.driver).checkout()
    page = CheckoutPage(inventory_page.driver)
    assert page.is_loaded(), "Setup failed: checkout information page did not load"
    return page


@pytest.fixture
def overview_page(checkout_page):
    """Valid checkout information submitted; sitting on the checkout overview."""
    checkout_page.submit_info(**config.CHECKOUT_INFO)
    page = OverviewPage(checkout_page.driver)
    assert page.is_loaded(), "Setup failed: overview page did not load"
    return page


@pytest.fixture
def completed_order(overview_page):
    """Order finished; sitting on the order-complete screen."""
    overview_page.finish()
    assert overview_page.is_order_complete(), "Setup failed: order was not completed"
    return overview_page


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """After each test phase, take a screenshot if the test failed."""
    report = yield
    if report.failed and report.when in ("setup", "call"):
        browser = item.funcargs.get("driver")
        if browser is not None:
            try:
                path = take_screenshot(browser, item.nodeid)
                image = file_to_base64(path)
                report.extras = getattr(report, "extras", []) + [
                    extras.png(image, "Failure screenshot")
                ]
            except Exception as error:  # never hide the real test failure
                print(f"Could not capture screenshot: {error}")
    return report