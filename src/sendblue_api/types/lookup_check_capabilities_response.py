# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["LookupCheckCapabilitiesResponse"]


class LookupCheckCapabilitiesResponse(BaseModel):
    checked_at: datetime
    """Time the check completed."""

    from_number: Optional[str] = None
    """Your dedicated line or null for a general fleet lookup."""

    imessage: Optional[bool] = None
    """iMessage reachability or null if inconclusive."""

    number: str
    """The recipient phone number."""

    rcs: Optional[bool] = None
    """RCS reachability or null if inconclusive."""
