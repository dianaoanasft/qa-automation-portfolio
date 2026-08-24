"""
API tests for Restful Booker's /booking endpoints: create, read, update, delete, and response schema validation.
"""
import pytest
import requests
from jsonschema import validate

BOOKING_SCHEMA = {
    "type": "object",
    "required": ["bookingid", "booking"],
    "properties": {
        "bookingid": {"type": "integer"},
        "booking": {
            "type": "object",
            "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
            "properties": {
                "firstname": {"type": "string"},
                "lastname": {"type": "string"},
                "totalprice": {"type": "integer"},
                "depositpaid": {"type": "boolean"},
                "bookingdates": {
                    "type": "object",
                    "required": ["checkin", "checkout"],
                    "properties": {
                        "checkin": {"type": "string"},
                        "checkout": {"type": "string"},
                    },
                },
            },
        },
    },
}


def _sample_booking(**overrides):
    """A small test-data factory: sensible defaults, override only what a test cares about."""
    booking = {
        "firstname": "Diana",
        "lastname": "QA",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-09-01", "checkout": "2026-09-05"},
        "additionalneeds": "Breakfast",
    }
    booking.update(overrides)
    return booking

@pytest.mark.api
@pytest.mark.smoke
def test_create_booking_returns_valid_schema(api_client):
    response = api_client.create_booking(_sample_booking())

    validate(instance=response, schema=BOOKING_SCHEMA)
    assert response["booking"]["firstname"] == "Diana"

@pytest.mark.api
@pytest.mark.smoke
def test_get_booking_returns_the_created_booking(api_client):
    created = api_client.create_booking(_sample_booking(firstname="Retrieve"))
    booking_id = created["bookingid"]

    fetched = api_client.get_booking(booking_id)

    assert fetched["firstname"] == "Retrieve"

@pytest.mark.api
@pytest.mark.regression
def test_update_booking_persists_changes(api_client):
    created = api_client.create_booking(_sample_booking(firstname="Before"))
    booking_id = created["bookingid"]

    api_client.update_booking(booking_id, _sample_booking(firstname="After"))

    fetched = api_client.get_booking(booking_id)
    assert fetched["firstname"] == "After"

@pytest.mark.api
@pytest.mark.regression
def test_delete_booking_removes_it(api_client):
    created = api_client.create_booking(_sample_booking(firstname="ToDelete"))
    booking_id = created["bookingid"]

    delete_response = api_client.delete_booking(booking_id)
    assert delete_response.status_code == 201

    # The booking should no longer be retrievable — get_booking calls
    # raise_for_status(), so a 404 here surfaces as an HTTPError.
    with pytest.raises(requests.exceptions.HTTPError):
        api_client.get_booking(booking_id)