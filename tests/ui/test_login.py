import pytest

from config.config import config
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_successful_login_redirects_to_inventory_page(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(config.SAUCEDEMO_USERNAME, config.SAUCEDEMO_PASSWORD)
    assert "inventory.html" in page.url

@pytest.mark.ui
@pytest.mark.regression
def test_locked_out_user_sees_error_message(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("locked_out_user", config.SAUCEDEMO_PASSWORD)

    assert "locked out" in login_page.get_error_message().lower()
    # A failed login must never navigate away from the login page.
    assert "inventory.html" not in page.url