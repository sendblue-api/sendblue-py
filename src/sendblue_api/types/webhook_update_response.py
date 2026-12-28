# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .webhook_configuration import WebhookConfiguration

__all__ = [
    "WebhookUpdateResponse",
    "Webhooks",
    "WebhooksCallCompleted",
    "WebhooksCallLog",
    "WebhooksContactCreated",
    "WebhooksContactProfile",
    "WebhooksDataDeletionCompleted",
    "WebhooksInboundCall",
    "WebhooksLineAssigned",
    "WebhooksLineBlocked",
    "WebhooksOutbound",
    "WebhooksReceive",
    "WebhooksSeatCreated",
    "WebhooksTypingIndicator",
    "WebhooksVerify",
    "WebhooksVoiceMemoTranscription",
]

WebhooksCallCompleted: TypeAlias = Union[str, WebhookConfiguration]

WebhooksCallLog: TypeAlias = Union[str, WebhookConfiguration]

WebhooksContactCreated: TypeAlias = Union[str, WebhookConfiguration]

WebhooksContactProfile: TypeAlias = Union[str, WebhookConfiguration]

WebhooksDataDeletionCompleted: TypeAlias = Union[str, WebhookConfiguration]

WebhooksInboundCall: TypeAlias = Union[str, WebhookConfiguration]

WebhooksLineAssigned: TypeAlias = Union[str, WebhookConfiguration]

WebhooksLineBlocked: TypeAlias = Union[str, WebhookConfiguration]

WebhooksOutbound: TypeAlias = Union[str, WebhookConfiguration]

WebhooksReceive: TypeAlias = Union[str, WebhookConfiguration]

WebhooksSeatCreated: TypeAlias = Union[str, WebhookConfiguration]

WebhooksTypingIndicator: TypeAlias = Union[str, WebhookConfiguration]

WebhooksVerify: TypeAlias = Union[str, WebhookConfiguration]

WebhooksVoiceMemoTranscription: TypeAlias = Union[str, WebhookConfiguration]


class Webhooks(BaseModel):
    call_completed: Optional[List[WebhooksCallCompleted]] = None
    """
    Webhooks fired once per call when its recording and transcript are final
    (deduplicate on call_id)
    """

    call_log: Optional[List[WebhooksCallLog]] = None
    """Webhooks for call log events"""

    contact_created: Optional[List[WebhooksContactCreated]] = None
    """Webhooks for contact created events"""

    contact_profile: Optional[List[WebhooksContactProfile]] = None
    """Webhooks for durable contact-profile publication completion and failure events"""

    data_deletion_completed: Optional[List[WebhooksDataDeletionCompleted]] = None
    """
    Signed confirmation that a deletion request's in-scope data was deleted and
    verified. Every destination must be signed by a per-URL secret, globalSecret or
    secret; a save that drops the account secret a destination relied on keeps that
    destination signed with it. Deduplicate by event_id.
    """

    global_secret: Optional[str] = FieldInfo(alias="globalSecret", default=None)
    """Signing fallback when a destination has no secret"""

    inbound_call: Optional[List[WebhooksInboundCall]] = None
    """Webhooks for inbound call events"""

    line_assigned: Optional[List[WebhooksLineAssigned]] = None
    """Webhooks for line assigned events"""

    line_blocked: Optional[List[WebhooksLineBlocked]] = None
    """Webhooks for line blocked events"""

    outbound: Optional[List[WebhooksOutbound]] = None
    """Webhooks for outbound message status updates"""

    receive: Optional[List[WebhooksReceive]] = None
    """Webhooks for inbound message events"""

    seat_created: Optional[List[WebhooksSeatCreated]] = None
    """Webhooks for seat created events"""

    secret: Optional[str] = None
    """
    Legacy account signing key used when neither the destination nor globalSecret
    supplies a key. Preserve this value exactly on replacement.
    """

    signing_mode: Optional[Literal["legacy", "raw_body_sha256"]] = FieldInfo(alias="signingMode", default=None)
    """Account-wide signing format. Omission preserves the existing mode."""

    typing_indicator: Optional[List[WebhooksTypingIndicator]] = None
    """Webhooks for typing indicator events"""

    verify: Optional[List[WebhooksVerify]] = None
    """One public HTTPS URL for Sendblue Verify events.

    The server issues the signing secret for a new URL, keeps it for the same URL
    and ignores any caller-supplied secret.
    """

    voice_memo_transcription: Optional[List[WebhooksVoiceMemoTranscription]] = None
    """
    Opt in to voice_memo_transcription.completed and
    voice_memo_transcription.unavailable. Deduplicate by event_id. Each notification
    includes message_handle and voice_memo_transcription.
    """


class WebhookUpdateResponse(BaseModel):
    message: Optional[str] = None

    raw_body_signing_available: Optional[bool] = FieldInfo(alias="rawBodySigningAvailable", default=None)

    raw_body_signing_self_service: Optional[bool] = FieldInfo(alias="rawBodySigningSelfService", default=None)

    revision: Optional[str] = None
    """Webhook revision after this update."""

    status: Optional[str] = None

    webhooks: Optional[Webhooks] = None
