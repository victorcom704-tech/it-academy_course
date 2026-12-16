from typing import Optional
from pydantic import BaseModel, Field


class BookingDates(BaseModel):
    checkin: str
    checkout: str


class Booking(BaseModel):
    firstname: str
    lastname: str
    totalprice: int = Field(gt=0)
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: Optional[str] = None


class CreateBookingResponse(BaseModel):
    bookingid: int
    booking: Booking


class BookingIdItem(BaseModel):
    bookingid: int
