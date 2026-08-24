from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Step one: customer information form
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')

        # Step two: order overview
        self.finish_button = page.locator('[data-test="finish"]')

        # Step three: confirmation
        self.confirmation_header = page.locator(".complete-header")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.fill(self.first_name_input, first_name)
        self.fill(self.last_name_input, last_name)
        self.fill(self.postal_code_input, postal_code)
        self.click(self.continue_button)

    def finish_order(self) -> None:
        self.click(self.finish_button)

    def get_confirmation_message(self) -> str:
        return self.text_of(self.confirmation_header)