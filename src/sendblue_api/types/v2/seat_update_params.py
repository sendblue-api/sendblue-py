# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["SeatUpdateParams"]


class SeatUpdateParams(TypedDict, total=False):
    forwarding_number: Required[Optional[str]]
    """Use E.164 format to set the destination or JSON null to clear it."""

    idempotency_key: Required[Annotated[str, PropertyInfo(alias="Idempotency-Key")]]
