# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "MessageListResponse",
    "Data",
    "DataLocation",
    "DataProcessing",
    "DataReplyTo",
    "DataThreadOriginator",
    "DataVoiceMemoTranscription",
    "Pagination",
]


class DataLocation(BaseModel):
    """Decoded Find My location share coordinates."""

    latitude: float

    longitude: float

    accuracy: Optional[float] = None
    """Horizontal accuracy in meters"""

    altitude: Optional[float] = None
    """Altitude in meters"""

    duration: Optional[str] = None
    """Share duration selected by the recipient"""

    timestamp: Optional[datetime] = None


class DataProcessing(BaseModel):
    """Processing of the original logical message, separate from an individual attempt.

    Unknown means authoritative lifecycle evidence is unavailable. Later native success can refine an earlier uncertain outcome.
    """

    state: Literal["processing", "succeeded", "failed", "uncertain", "unknown"]

    retry_pending: Optional[bool] = None
    """An automatic retry reservation is pending.

    False alone does not establish finality or non-delivery.
    """

    revision: Optional[int] = None
    """Monotonically increasing per message; use this to order lifecycle notifications.

    Absent for unknown legacy records.
    """


class DataReplyTo(BaseModel):
    """Immediate parent of an iMessage inline reply.

    The target must belong to the same
    account, conversation, and sending line. In a group, any of your lines that is a member
    can also reply to a message another of your lines received or sent. Wait until a
    message you sent has status `SENT` or `DELIVERED` before you reply to it.
    """

    message_handle: str
    """Public handle of the immediate parent message"""

    part_index: Optional[int] = None
    """Advanced override for a known part of a multipart target.

    Omit this in normal reply requests and never guess it; requests default to 0.
    When replying to an attachment represented by its own webhook, use that
    webhook's `message_handle` and omit `part_index` so Sendblue can use the stored
    authoritative part. Responses omit it when no authoritative immediate-parent
    part is available.
    """


class DataThreadOriginator(BaseModel):
    """Message that originated an iMessage inline-reply thread."""

    message_handle: str
    """Public handle of the thread's root message"""

    part: Optional[str] = None
    """Opaque Apple thread-originator part descriptor"""


class DataVoiceMemoTranscription(BaseModel):
    """Available for eligible inbound voice messages.

    Delivery and playback do not wait for transcription. Absent for unsupported messages.
    """

    status: Literal["pending", "completed", "unavailable"]

    text: Optional[str] = None
    """The sender's words when completed, otherwise null."""


class Data(BaseModel):
    account_email: Optional[str] = FieldInfo(alias="accountEmail", default=None)
    """Email of the account"""

    content: Optional[str] = None
    """Message content"""

    date_sent: Optional[datetime] = None
    """When the message was sent"""

    date_updated: Optional[datetime] = None
    """When the message was last updated"""

    error_code: Optional[int] = None
    """Numeric error code if message failed"""

    error_detail: Optional[str] = None
    """Detailed error information"""

    error_key: Optional[str] = None
    """Stable identifier of the rule that declined the message, e.g.

    `PRE_REPLY_LIMIT_REACHED` or `OPTED_OUT`. Branch on this field. `null` when the
    message was not declined by a rule.
    """

    error_message: Optional[str] = None
    """Error message if message failed"""

    error_reason: Optional[str] = None
    """Error reason if message failed"""

    from_number: Optional[str] = None
    """Sender phone number"""

    group_display_name: Optional[str] = None
    """Display name for group messages"""

    group_id: Optional[str] = None
    """Group ID for group messages"""

    is_outbound: Optional[bool] = None
    """Whether this is an outbound message"""

    is_reaction: Optional[bool] = None
    """
    Present as true only for positively identified inbound reaction additions or
    removals. The handle identifies the reaction event and cannot be an inline-reply
    target. Absence does not establish replyability.
    """

    location: Optional[DataLocation] = None
    """Decoded Find My location share coordinates."""

    media_url: Optional[str] = None
    """URL of attached media"""

    message_handle: Optional[str] = None
    """Unique message identifier"""

    message_type: Optional[Literal["message", "group", "location"]] = None

    number: Optional[str] = None
    """Primary phone number (to_number for outbound, from_number for inbound)"""

    opted_out: Optional[bool] = None
    """Whether the recipient has opted out"""

    participants: Optional[List[str]] = None
    """List of participants for group messages"""

    plan: Optional[str] = None
    """Account plan used for this message"""

    processing: Optional[DataProcessing] = None
    """Processing of the original logical message, separate from an individual attempt.

    Unknown means authoritative lifecycle evidence is unavailable. Later native
    success can refine an earlier uncertain outcome.
    """

    reaction_removed: Optional[bool] = None
    """False for an addition; true for a removal of the indicated reaction."""

    reaction_target_guid: Optional[str] = None
    """Apple's GUID of the message reacted to, not a Sendblue message_handle.

    Present with the other structured reaction fields.
    """

    reaction_target_message_handle: Optional[str] = None
    """Sendblue handle of the verified original in the same account and conversation.

    Omitted when the original is unknown, ambiguous or out of scope.
    """

    reaction_target_part: Optional[int] = None
    """Zero-based Apple part index of the target. Whole-message reactions use 0."""

    reaction_type: Optional[str] = None
    """
    Standard reaction name (love, like, dislike, laugh, emphasize, question) or the
    exact emoji.
    """

    reply_to: Optional[DataReplyTo] = None
    """Immediate parent of an iMessage inline reply.

    The target must belong to the same account, conversation, and sending line. In a
    group, any of your lines that is a member can also reply to a message another of
    your lines received or sent. Wait until a message you sent has status `SENT` or
    `DELIVERED` before you reply to it.
    """

    seat_id: Optional[str] = None
    """UUID of the seat that sent the message.

    Present when `seat_id` was provided on send, or for dashboard-originated group
    messages.
    """

    send_style: Optional[
        Literal[
            "celebration",
            "shooting_star",
            "fireworks",
            "lasers",
            "love",
            "confetti",
            "balloons",
            "spotlight",
            "echo",
            "invisible",
            "gentle",
            "loud",
            "slam",
        ]
    ] = None
    """The iMessage expressive message style"""

    sendblue_number: Optional[str] = None
    """Sendblue phone number used"""

    sender_email: Optional[str] = None
    """Email of the seat (user) that sent the message.

    Auto-populated when a `seat_id` is provided on send. `null` for messages sent
    without a `seat_id`.
    """

    service: Optional[Literal["iMessage", "SMS", "RCS"]] = None
    """The messaging service used"""

    status: Optional[
        Literal[
            "REGISTERED",
            "PENDING",
            "SENT",
            "DELIVERED",
            "RECEIVED",
            "QUEUED",
            "ERROR",
            "DECLINED",
            "ACCEPTED",
            "SUCCESS",
        ]
    ] = None

    thread_originator: Optional[DataThreadOriginator] = None
    """Message that originated an iMessage inline-reply thread."""

    to_number: Optional[str] = None
    """Recipient phone number"""

    voice_memo_transcription: Optional[DataVoiceMemoTranscription] = None
    """Available for eligible inbound voice messages.

    Delivery and playback do not wait for transcription. Absent for unsupported
    messages.
    """

    was_downgraded: Optional[bool] = None
    """Whether the message was downgraded from iMessage to SMS"""


class Pagination(BaseModel):
    has_more: Optional[bool] = FieldInfo(alias="hasMore", default=None)
    """Whether there are more messages available"""

    limit: Optional[int] = None
    """Number of messages returned in this request"""

    offset: Optional[int] = None
    """Number of messages skipped"""

    total: Optional[int] = None
    """Total number of messages matching the filters"""


class MessageListResponse(BaseModel):
    data: Optional[List[Data]] = None

    pagination: Optional[Pagination] = None

    status: Optional[str] = None
