# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["LookupCheckCapabilitiesParams"]


class LookupCheckCapabilitiesParams(TypedDict, total=False):
    number: Required[str]
    """Recipient phone number in E.164 format."""

    from_number: str
    """Dedicated Sendblue number in E.164 format."""
