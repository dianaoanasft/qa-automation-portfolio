from playwright.sync_api import Page

from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_items = page.locator(".cart_item")
        self.checkout_button = page.locator('[data-test="checkout"]')

    def get_item_names(self) -> list[str]:
        return self.cart_items.locator(".inventory_item_name").all_inner_texts()

    def remove_item(self, item_name: str) -> None:
        item = self.cart_items.filter(has_text=item_name)
        item.get_by_role("button", name="Remove").click()

    def checkout(self) -> None:
        self.click(self.checkout_button)