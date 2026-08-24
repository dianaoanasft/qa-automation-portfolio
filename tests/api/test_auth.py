"""
API tests for Restful Booker authentication.
"""
import pytest
import requests

from api_client.booking_client import BookingClient
from config.config import config


@pytest.mark.api
@pytest.mark.smoke
def test_valid_credentials_return_a_token():
    client = BookingClient(base_url=config.BOOKER_BASE_URL)
    client.authenticate(config.BOOKER_USERNAME, config.BOOKER_PASSWORD)
    assert client.token is not None
    assert len(client.token) > 0

@pytest.mark.api
@pytest.mark.regression
def test_invalid_credentials_are_rejected():
    # Restful Booker doesn't return an HTTP error status for bad
    # credentials — it returns 200 with {"reason": "Bad credentials"}
    # instead of a token.
    response = requests.post(
        f"{config.BOOKER_BASE_URL}/auth",
        json={"username": "wrong_user", "password": "wrong_pass"},
    )
    assert response.status_code == 200
    assert "token" not in response.json()
    assert response.json().get("reason") == "Bad credentials"