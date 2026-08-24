from playwright.sync_api import Page

from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_to_cart(self, item_name: str) -> None:
        item = self.page.locator(".inventory_item").filter(has_text=item_name)
        item.get_by_role("button", name="Add to cart").click()

    def get_cart_count(self) -> int:
        """Returns 0 if the badge isn't showing (empty cart) instead of raising."""
        if not self.is_visible(self.cart_badge):
            return 0
        return int(self.text_of(self.cart_badge))

    def go_to_cart(self) -> None:
        self.click(self.cart_link)