import pytest

from api_client.booking_client import BookingClient
from config.config import config


@pytest.fixture(scope="session")
def api_client() -> BookingClient:
    client = BookingClient(base_url=config.BOOKER_BASE_URL)
    client.authenticate(config.BOOKER_USERNAME, config.BOOKER_PASSWORD)
    return client