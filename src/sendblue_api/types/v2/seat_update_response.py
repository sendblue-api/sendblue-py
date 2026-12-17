# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["SeatUpdateResponse", "Seat"]


class Seat(BaseModel):
    email: Optional[str] = None

    forwarding_number: Optional[str] = None

    seat_id: str


class SeatUpdateResponse(BaseModel):
    seat: Seat

    status: Literal["OK"]
