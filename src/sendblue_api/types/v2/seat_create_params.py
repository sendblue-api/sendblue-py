# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["SeatCreateParams"]


class SeatCreateParams(TypedDict, total=False):
    email: Required[str]

    idempotency_key: Required[Annotated[str, PropertyInfo(alias="Idempotency-Key")]]

    forwarding_number: str
    """Individual forwarding destination in E.164 format. Omit to leave it unset."""

    role: Literal["member"]

    send_invitation: bool
    """Set to false to create the seat without sending an invitation email."""
