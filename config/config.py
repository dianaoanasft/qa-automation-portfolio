import os

from dotenv import load_dotenv

load_dotenv()

class Config:
    # --- UI target: SauceDemo ---
    SAUCEDEMO_BASE_URL: str = os.getenv("SAUCEDEMO_BASE_URL", "https://www.saucedemo.com")
    SAUCEDEMO_USERNAME: str = os.getenv("SAUCEDEMO_USERNAME", "standard_user")
    SAUCEDEMO_PASSWORD: str = os.getenv("SAUCEDEMO_PASSWORD", "secret_sauce")

    # --- API target: Restful Booker ---
    BOOKER_BASE_URL: str = os.getenv("BOOKER_BASE_URL", "https://restful-booker.herokuapp.com")
    BOOKER_USERNAME: str = os.getenv("BOOKER_USERNAME", "admin")
    BOOKER_PASSWORD: str = os.getenv("BOOKER_PASSWORD", "password123")

    # --- Playwright execution ---
    # Environment variables are always strings, so "false" must be compared
    # as text, not treated as a Python bool (bool("false") is True!).
    HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
    DEFAULT_TIMEOUT_MS: int = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))

config = Config()