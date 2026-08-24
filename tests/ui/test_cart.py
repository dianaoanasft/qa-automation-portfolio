import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

ITEM_NAME = "Sauce Labs Backpack"

@pytest.mark.ui
@pytest.mark.smoke
def test_adding_item_updates_cart_badge(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)

    inventory_page.add_to_cart(ITEM_NAME)

    assert inventory_page.get_cart_count() == 1

@pytest.mark.ui
@pytest.mark.regression
def test_cart_page_lists_added_item(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_to_cart(ITEM_NAME)
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)

    assert ITEM_NAME in cart_page.get_item_names()

@pytest.mark.ui
@pytest.mark.regression
def test_removing_item_clears_cart(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_to_cart(ITEM_NAME)
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    cart_page.remove_item(ITEM_NAME)

    assert cart_page.get_item_names() == []