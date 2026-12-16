import requests
from config import settings
from models.booking import Booking, BookingIdItem, CreateBookingResponse


# GetBookingIds
def test_get_booking_ids_positive(session):
    response = session.get(f"{settings.base_url}/booking", timeout=settings.timeout)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    if data:
        BookingIdItem.model_validate(data[0])


def test_get_booking_ids_negative_filter(session):
    params = {"firstname": "NonExistentName99999"}
    response = session.get(
        f"{settings.base_url}/booking", params=params, timeout=settings.timeout
    )
    assert response.status_code == 200
    assert response.json() == []


# GetBooking
def test_get_booking_positive(session, created_booking_id):
    response = session.get(
        f"{settings.base_url}/booking/{created_booking_id}", timeout=settings.timeout
    )
    assert response.status_code == 200
    Booking.model_validate(response.json())


def test_get_booking_negative_not_found(session):
    response = session.get(
        f"{settings.base_url}/booking/999999999", timeout=settings.timeout
    )
    assert response.status_code == 404


# CreateBooking
def test_create_booking_positive(session, booking_payload):
    response = session.post(
        f"{settings.base_url}/booking",
        json=booking_payload.model_dump(),
        timeout=settings.timeout,
    )
    assert response.status_code == 200
    parsed = CreateBookingResponse.model_validate(response.json())
    assert parsed.booking.firstname == booking_payload.firstname

    session.delete(
        f"{settings.base_url}/booking/{parsed.bookingid}", timeout=settings.timeout
    )


def test_create_booking_negative_empty_body(session):
    response = session.post(
        f"{settings.base_url}/booking", json={}, timeout=settings.timeout
    )
    assert response.status_code == 500


# DeleteBooking
def test_delete_booking_positive(session, booking_payload):
    create_resp = session.post(
        f"{settings.base_url}/booking",
        json=booking_payload.model_dump(),
        timeout=settings.timeout,
    )
    booking_id = CreateBookingResponse.model_validate(create_resp.json()).bookingid

    delete_resp = session.delete(
        f"{settings.base_url}/booking/{booking_id}", timeout=settings.timeout
    )
    assert delete_resp.status_code == 201


def test_delete_booking_negative_unauthorized(created_booking_id):
    response = requests.delete(
        f"{settings.base_url}/booking/{created_booking_id}", timeout=settings.timeout
    )
    assert response.status_code == 403
