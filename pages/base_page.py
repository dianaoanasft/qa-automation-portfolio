from playwright.sync_api import Locator, Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, url: str) -> None:
        """Navigates to a URL and waits until the page has fully loaded."""
        self.page.goto(url, wait_until="load")

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, text: str) -> None:
        """Clears the field first, then types — avoids leftover text from a previous test."""
        locator.fill(text)

    def text_of(self, locator: Locator) -> str:
        return locator.inner_text()

    def is_visible(self, locator: Locator) -> bool:
        return locator.is_visible()