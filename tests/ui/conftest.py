import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from config.config import config
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def playwright_instance():
    """Starts the Playwright driver process once, and stops it at the end of the run."""
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright, headed: bool) -> Browser:
    """
    Launches a single Chromium process for the entire test session.

    Session scope matters here for speed: launching a browser process takes
    roughly 300-500ms, which would add up fast if every one of dozens of
    tests paid that cost. Instead we launch once and give each test its own
    lightweight `context` (see below) for isolation.
    """
    launch_headless = False if headed else config.HEADLESS
    browser = playwright_instance.chromium.launch(headless=launch_headless)
    yield browser
    browser.close()


@pytest.fixture
def context(browser: Browser) -> BrowserContext:
    """
    A fresh browser context (cookies, local storage, cache all empty) for
    every test — the Playwright equivalent of opening a new incognito
    window. This is what actually gives us test isolation: two tests can
    run back-to-back on the same `browser` without one test's login session
    leaking into the next test.
    """
    context = browser.new_context(viewport={"width": 1366, "height": 768})
    yield context
    context.close()


@pytest.fixture
def page(context: BrowserContext) -> Page:
    """A single tab inside the per-test context, with a default action timeout applied."""
    page = context.new_page()
    page.set_default_timeout(config.DEFAULT_TIMEOUT_MS)
    yield page
    page.close()


@pytest.fixture
def logged_in_page(page: Page) -> Page:
    """
    Convenience fixture for tests whose scenario starts *after* login
    (cart, checkout). It performs the login flow through the Page Object
    layer once, so those test files can stay focused on the behaviour
    they're actually verifying instead of repeating login steps.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(config.SAUCEDEMO_USERNAME, config.SAUCEDEMO_PASSWORD)
    return page