import pytest
import requests
from config import settings
from models.auth import GetTokenRequest, GetTokenResponse
from models.booking import Booking, BookingDates, CreateBookingResponse


@pytest.fixture(scope="session")
def auth_token() -> str:
    payload = GetTokenRequest(
        username=settings.admin_username, password=settings.admin_password
    )
    response = requests.post(
        f"{settings.base_url}/auth", json=payload.model_dump(), timeout=settings.timeout
    )
    assert response.status_code == 200
    return GetTokenResponse.model_validate(response.json()).token


@pytest.fixture(scope="session")
def session(auth_token: str):
    with requests.Session() as s:
        s.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )
        s.cookies.set("token", auth_token)
        yield s


@pytest.fixture
def booking_payload() -> Booking:
    return Booking(
        firstname="Ivan",
        lastname="Ivanov",
        totalprice=150,
        depositpaid=True,
        bookingdates=BookingDates(checkin="2026-12-15", checkout="2026-12-20"),
        additionalneeds="Breakfast",
    )


@pytest.fixture
def created_booking_id(session, booking_payload):
    response = session.post(
        f"{settings.base_url}/booking",
        json=booking_payload.model_dump(),
        timeout=settings.timeout,
    )
    assert response.status_code == 200
    booking_id = CreateBookingResponse.model_validate(response.json()).bookingid

    yield booking_id

    session.delete(
        f"{settings.base_url}/booking/{booking_id}", timeout=settings.timeout
    )
