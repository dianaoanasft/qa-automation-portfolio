import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage

ITEM_NAME = "Sauce Labs Backpack"

@pytest.mark.ui
@pytest.mark.smoke
def test_completing_checkout_shows_confirmation(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_to_cart(ITEM_NAME)
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    cart_page.checkout()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_customer_info("Diana", "QA", "010101")
    checkout_page.finish_order()

    assert checkout_page.get_confirmation_message() == "Thank you for your order!"