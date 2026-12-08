"""Module 2 - Product Inventory (TC-PROD-001 to TC-PROD-013)."""
import pytest

from config import config
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.inventory

PRODUCT_NAMES = [name for name, _ in config.PRODUCTS]
PRODUCT_PRICES = [price for _, price in config.PRODUCTS]


@pytest.mark.functional
@pytest.mark.smoke
def test_tc_prod_001_inventory_page_loads(inventory_page):
    assert inventory_page.get_title_text() == "Products"
    assert "inventory.html" in inventory_page.get_current_url()


@pytest.mark.functional
@pytest.mark.data_validation
def test_tc_prod_002_product_count(inventory_page):
    assert inventory_page.get_item_count() == len(config.PRODUCTS)


@pytest.mark.functional
@pytest.mark.ui
def test_tc_prod_003_product_names(inventory_page):
    names = inventory_page.get_item_names()
    assert names == PRODUCT_NAMES
    assert all(name.strip() for name in names), "A product name is empty"


@pytest.mark.data_validation
def test_tc_prod_004_product_prices(inventory_page):
    assert inventory_page.get_item_prices() == PRODUCT_PRICES


@pytest.mark.positive
def test_tc_prod_005_add_one_product(inventory_page):
    product = PRODUCT_NAMES[0]
    inventory_page.add_to_cart(product)
    assert inventory_page.get_cart_count() == 1
    assert inventory_page.get_button_text(product) == "Remove"


@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.parametrize("quantity", [2, 6], ids=["two-products", "all-six"])
def test_tc_prod_006_add_multiple_products(inventory_page, quantity):
    for product in PRODUCT_NAMES[:quantity]:
        inventory_page.add_to_cart(product)
    assert inventory_page.get_cart_count() == quantity


@pytest.mark.positive
def test_tc_prod_007_remove_product(inventory_page):
    first, second = PRODUCT_NAMES[0], PRODUCT_NAMES[1]
    inventory_page.add_to_cart(first)
    inventory_page.add_to_cart(second)
    assert inventory_page.get_cart_count() == 2
    inventory_page.remove_from_cart(first)
    assert inventory_page.get_cart_count() == 1
    inventory_page.remove_from_cart(second)
    assert inventory_page.get_cart_count() == 0


@pytest.mark.functional
def test_tc_prod_008_sort_name_a_to_z(inventory_page):
    # The default order is already A-Z, so switch to Z-A first. Otherwise the
    # test would pass even if sorting did nothing.
    inventory_page.sort_by(InventoryPage.SORT_NAME_ZA)
    assert inventory_page.get_item_names() != PRODUCT_NAMES, "Z-A sort did not change the order"
    inventory_page.sort_by(InventoryPage.SORT_NAME_AZ)
    assert inventory_page.get_item_names() == sorted(PRODUCT_NAMES)


@pytest.mark.functional
def test_tc_prod_009_sort_name_z_to_a(inventory_page):
    inventory_page.sort_by(InventoryPage.SORT_NAME_ZA)
    assert inventory_page.get_item_names() == sorted(PRODUCT_NAMES, reverse=True)


@pytest.mark.functional
@pytest.mark.data_validation
def test_tc_prod_010_sort_price_low_to_high(inventory_page):
    inventory_page.sort_by(InventoryPage.SORT_PRICE_LOW_HIGH)
    assert inventory_page.get_item_prices() == sorted(PRODUCT_PRICES)


@pytest.mark.functional
@pytest.mark.data_validation
def test_tc_prod_011_sort_price_high_to_low(inventory_page):
    inventory_page.sort_by(InventoryPage.SORT_PRICE_HIGH_LOW)
    assert inventory_page.get_item_prices() == sorted(PRODUCT_PRICES, reverse=True)


@pytest.mark.ui
def test_tc_prod_012_product_descriptions_visible(inventory_page):
    descriptions = inventory_page.get_item_descriptions()
    assert len(descriptions) == len(config.PRODUCTS)
    assert all(text.strip() for text in descriptions), "A product description is empty"


@pytest.mark.regression
def test_tc_prod_013_cart_persists_after_refresh(inventory_page):
    inventory_page.add_to_cart(PRODUCT_NAMES[0])
    inventory_page.refresh()
    assert inventory_page.get_cart_count() == 1