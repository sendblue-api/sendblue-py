# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .webhook_configuration_param import WebhookConfigurationParam

__all__ = [
    "WebhookUpdateParams",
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


class WebhookUpdateParams(TypedDict, total=False):
    webhooks: Required[Webhooks]

    confirmed_signing_mode: Annotated[Literal["legacy", "raw_body_sha256"], PropertyInfo(alias="confirmedSigningMode")]
    """For a deliberate self-service switch only.

    Requires expectedRevision and the same webhooks.signingMode. New self-service
    raw activations require a global signing key.
    """

    expected_revision: Annotated[str, PropertyInfo(alias="expectedRevision")]
    """Optional webhook revision from GET. Omit for unconditional replacement."""


WebhooksCallCompleted: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksCallLog: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksContactCreated: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksContactProfile: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksDataDeletionCompleted: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksInboundCall: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksLineAssigned: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksLineBlocked: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksOutbound: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksReceive: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksSeatCreated: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksTypingIndicator: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksVerify: TypeAlias = Union[str, WebhookConfigurationParam]

WebhooksVoiceMemoTranscription: TypeAlias = Union[str, WebhookConfigurationParam]


class Webhooks(TypedDict, total=False):
    call_completed: SequenceNotStr[WebhooksCallCompleted]
    """
    Webhooks fired once per call when its recording and transcript are final
    (deduplicate on call_id)
    """

    call_log: SequenceNotStr[WebhooksCallLog]
    """Webhooks for call log events"""

    contact_created: SequenceNotStr[WebhooksContactCreated]
    """Webhooks for contact created events"""

    contact_profile: SequenceNotStr[WebhooksContactProfile]
    """Webhooks for durable contact-profile publication completion and failure events"""

    data_deletion_completed: SequenceNotStr[WebhooksDataDeletionCompleted]
    """
    Signed confirmation that a deletion request's in-scope data was deleted and
    verified. Every destination must be signed by a per-URL secret, globalSecret or
    secret; a save that drops the account secret a destination relied on keeps that
    destination signed with it. Deduplicate by event_id.
    """

    global_secret: Annotated[str, PropertyInfo(alias="globalSecret")]
    """Signing fallback when a destination has no secret"""

    inbound_call: SequenceNotStr[WebhooksInboundCall]
    """Webhooks for inbound call events"""

    line_assigned: SequenceNotStr[WebhooksLineAssigned]
    """Webhooks for line assigned events"""

    line_blocked: SequenceNotStr[WebhooksLineBlocked]
    """Webhooks for line blocked events"""

    outbound: SequenceNotStr[WebhooksOutbound]
    """Webhooks for outbound message status updates"""

    receive: SequenceNotStr[WebhooksReceive]
    """Webhooks for inbound message events"""

    seat_created: SequenceNotStr[WebhooksSeatCreated]
    """Webhooks for seat created events"""

    secret: str
    """
    Legacy account signing key used when neither the destination nor globalSecret
    supplies a key. Preserve this value exactly on replacement.
    """

    signing_mode: Annotated[Literal["legacy", "raw_body_sha256"], PropertyInfo(alias="signingMode")]
    """Account-wide signing format. Omission preserves the existing mode."""

    typing_indicator: SequenceNotStr[WebhooksTypingIndicator]
    """Webhooks for typing indicator events"""

    verify: SequenceNotStr[WebhooksVerify]
    """One public HTTPS URL for Sendblue Verify events.

    The server issues the signing secret for a new URL, keeps it for the same URL
    and ignores any caller-supplied secret.
    """

    voice_memo_transcription: SequenceNotStr[WebhooksVoiceMemoTranscription]
    """
    Opt in to voice_memo_transcription.completed and
    voice_memo_transcription.unavailable. Deduplicate by event_id. Each notification
    includes message_handle and voice_memo_transcription.
    """
