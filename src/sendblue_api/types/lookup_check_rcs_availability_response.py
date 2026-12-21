# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["LookupCheckRcsAvailabilityResponse"]


class LookupCheckRcsAvailabilityResponse(BaseModel):
    available: bool
    """RCS reachability from this line at lookup time."""

    from_number: str

    number: str
