# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["SeatCreateResponse", "Seat"]


class Seat(BaseModel):
    email: str

    forwarding_number: Optional[str] = None

    invitation_email_delivery: Literal["sent", "queued", "skipped", "failed", "unknown"]
    """
    `sent` means the email provider accepted the invitation. `queued` means delivery
    is pending. `skipped` means email was disabled. `failed` leaves the seat in
    place. `unknown` means the seat exists but the invitation outcome could not be
    confirmed. A retry with the same key does not send another invitation.
    """

    seat_id: str


class SeatCreateResponse(BaseModel):
    seat: Seat

    status: Literal["OK"]
