from typing import Any

import requests


class BookingClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.token: str | None = None

    def authenticate(self, username: str, password: str) -> None:
        """
        Calls POST /auth and stores the returned token as a cookie on the
        session, so every subsequent request from this client is
        automatically authenticated without repeating this step.
        """
        response = self.session.post(
            f"{self.base_url}/auth",
            json={"username": username, "password": password},
        )
        response.raise_for_status()
        self.token = response.json()["token"]
        self.session.cookies.set("token", self.token)

    def create_booking(self, booking_payload: dict[str, Any]) -> dict[str, Any]:
        """POST /booking — does not require authentication."""
        response = self.session.post(f"{self.base_url}/booking", json=booking_payload)
        response.raise_for_status()
        return response.json()

    def get_booking(self, booking_id: int) -> dict[str, Any]:
        """GET /booking/{id}"""
        response = self.session.get(f"{self.base_url}/booking/{booking_id}")
        response.raise_for_status()
        return response.json()

    def update_booking(self, booking_id: int, booking_payload: dict[str, Any]) -> dict[str, Any]:
        """PUT /booking/{id} — full replace, requires authentication."""
        response = self.session.put(f"{self.base_url}/booking/{booking_id}", json=booking_payload)
        response.raise_for_status()
        return response.json()

    def delete_booking(self, booking_id: int) -> requests.Response:
        """
        DELETE /booking/{id} — requires authentication.
        Returns the raw Response (not .json()) because Restful Booker
        replies with an empty body and status 201 on success — there's
        nothing to parse, the status code itself is what tests assert on.
        """
        response = self.session.delete(f"{self.base_url}/booking/{booking_id}")
        return response