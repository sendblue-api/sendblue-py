# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["GroupSendMessageParams", "ReplyTo", "TextFormatting"]


class GroupSendMessageParams(TypedDict, total=False):
    from_number: Required[str]
    """**REQUIRED** - The phone number to send from.

    Must be one of your registered Sendblue phone numbers in E.164 format. Without
    this parameter, the message will fail to send.
    """

    content: str
    """Message text content"""

    group_id: str
    """Unique identifier for an existing group"""

    media_url: str
    """URL of a single media file to send (mutually exclusive with `media_urls`)"""

    media_urls: SequenceNotStr[str]
    """
    Array of 2–20 HTTPS media URLs to send as a single swipeable iMessage group
    carousel (requires a V3 Mac line; mutually exclusive with `media_url`)
    """

    numbers: SequenceNotStr[str]
    """Array of recipient phone numbers in E.164 format"""

    reply_to: ReplyTo
    """Immediate parent of an iMessage inline reply.

    The target must belong to the same account, conversation, and sending line. In a
    group, any of your lines that is a member can also reply to a message another of
    your lines received or sent. Wait until a message you sent has status `SENT` or
    `DELIVERED` before you reply to it.
    """

    seat_id: str
    """Optional.

    Identifies the seat (user) sending the group message so it is attributed to a
    specific rep. Accepts either the seat UUID or the Firebase Auth subject. When
    provided, `sender_email` is auto-populated on the message record and webhook
    payloads. Returns 400 if the seat is not found.
    """

    text_formatting: Iterable[TextFormatting]
    """
    Optional additive native text styles indexed in UTF-16 code units of the exact
    submitted content. Empty array retains the ordinary plain-text path. Ranges
    cannot split surrogate pairs. Requires an updated V2 Mac worker/native helper,
    macOS 15+ and an existing native iMessage path. Other transports, older
    workers/hosts and AppleScript paths remain plain text; routing and fallback
    policy do not change. Cannot be combined with app_card. Recipient rendering
    requires compatible Apple Messages.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]


class ReplyTo(TypedDict, total=False):
    """Immediate parent of an iMessage inline reply.

    The target must belong to the same
    account, conversation, and sending line. In a group, any of your lines that is a member
    can also reply to a message another of your lines received or sent. Wait until a
    message you sent has status `SENT` or `DELIVERED` before you reply to it.
    """

    message_handle: Required[str]
    """Public handle of the immediate parent message"""

    part_index: int
    """Advanced override for a known part of a multipart target.

    Omit this in normal reply requests and never guess it; requests default to 0.
    When replying to an attachment represented by its own webhook, use that
    webhook's `message_handle` and omit `part_index` so Sendblue can use the stored
    authoritative part. Responses omit it when no authoritative immediate-parent
    part is available.
    """


class TextFormatting(TypedDict, total=False):
    length: Required[int]

    start: Required[int]

    styles: Required[List[Literal["bold", "italic", "underline", "strikethrough"]]]
