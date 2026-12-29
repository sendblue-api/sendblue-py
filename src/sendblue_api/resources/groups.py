# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

import httpx

from ..types import group_modify_params, group_send_message_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.message_response import MessageResponse
from ..types.group_modify_response import GroupModifyResponse

__all__ = ["GroupsResource", "AsyncGroupsResource"]


class GroupsResource(SyncAPIResource):
    """Operations for group messaging (beta)"""

    @cached_property
    def with_raw_response(self) -> GroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return GroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return GroupsResourceWithStreamingResponse(self)

    def modify(
        self,
        *,
        group_id: str,
        modify_type: Literal["add_recipient", "remove_recipient"],
        number: str,
        from_number: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GroupModifyResponse:
        """
        Add an external participant to, or remove one from, an existing iMessage group
        chat (beta feature). Success is reported only after the change is verified on
        the device: the group's persisted membership changed and Sendblue's participant
        state matches it. Removal requires the group to have at least four total members
        before the operation and does not require the group's creator. Only iMessage
        groups are supported. An account may also add a different active dedicated
        Sendblue line assigned to that same account. That addition requires an explicit
        from_number; company-owned line removal and self-target operations remain
        unsupported.

        Args:
          group_id: Group identifier

          modify_type: Type of modification to perform

          number: External participant to add or remove, in E.164 format (or an iMessage email
              address). An account may also add a different active dedicated Sendblue line
              currently assigned to that same account, with explicit from_number.
              Company-owned line removal, shared lines, and adding the acting line itself are
              not supported.

          from_number: The Sendblue line to act from. It must belong to the account and already be a
              participant of the group. Free API accounts must provide it. It is also required
              for every account-owned line addition. For external-participant changes, other
              accounts may omit it only when exactly one account line participates in the
              group. With no participating account line the request fails with
              `line_not_registered`; with multiple lines it fails with
              `ambiguous_sending_line`. No change is attempted in either case.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/modify-group",
            body=maybe_transform(
                {
                    "group_id": group_id,
                    "modify_type": modify_type,
                    "number": number,
                    "from_number": from_number,
                },
                group_modify_params.GroupModifyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=GroupModifyResponse,
        )

    def send_message(
        self,
        *,
        from_number: str,
        content: str | Omit = omit,
        group_id: str | Omit = omit,
        media_url: str | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        numbers: SequenceNotStr[str] | Omit = omit,
        reply_to: group_send_message_params.ReplyTo | Omit = omit,
        seat_id: str | Omit = omit,
        text_formatting: Iterable[group_send_message_params.TextFormatting] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageResponse:
        """
        Send a text, single-media, or carousel (`media_urls`) message to a group of
        recipients. Provide at least one of `content`, `media_url`, or `media_urls`.

        Args:
          from_number: **REQUIRED** - The phone number to send from. Must be one of your registered
              Sendblue phone numbers in E.164 format. Without this parameter, the message will
              fail to send.

          content: Message text content

          group_id: Unique identifier for an existing group

          media_url: URL of a single media file to send (mutually exclusive with `media_urls`)

          media_urls: Array of 2–20 HTTPS media URLs to send as a single swipeable iMessage group
              carousel (requires a V3 Mac line; mutually exclusive with `media_url`)

          numbers: Array of recipient phone numbers in E.164 format

          reply_to: Immediate parent of an iMessage inline reply. The target must belong to the same
              account, conversation, and sending line. In a group, any of your lines that is a
              member can also reply to a message another of your lines received or sent. Wait
              until a message you sent has status `SENT` or `DELIVERED` before you reply to
              it.

          seat_id: Optional. Identifies the seat (user) sending the group message so it is
              attributed to a specific rep. Accepts either the seat UUID or the Firebase Auth
              subject. When provided, `sender_email` is auto-populated on the message record
              and webhook payloads. Returns 400 if the seat is not found.

          text_formatting: Optional additive native text styles indexed in UTF-16 code units of the exact
              submitted content. Empty array retains the ordinary plain-text path. Ranges
              cannot split surrogate pairs. Requires an updated V2 Mac worker/native helper,
              macOS 15+ and an existing native iMessage path. Other transports, older
              workers/hosts and AppleScript paths remain plain text; routing and fallback
              policy do not change. Cannot be combined with app_card. Recipient rendering
              requires compatible Apple Messages.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/api/send-group-message",
            body=maybe_transform(
                {
                    "from_number": from_number,
                    "content": content,
                    "group_id": group_id,
                    "media_url": media_url,
                    "media_urls": media_urls,
                    "numbers": numbers,
                    "reply_to": reply_to,
                    "seat_id": seat_id,
                    "text_formatting": text_formatting,
                },
                group_send_message_params.GroupSendMessageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageResponse,
        )


class AsyncGroupsResource(AsyncAPIResource):
    """Operations for group messaging (beta)"""

    @cached_property
    def with_raw_response(self) -> AsyncGroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return AsyncGroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return AsyncGroupsResourceWithStreamingResponse(self)

    async def modify(
        self,
        *,
        group_id: str,
        modify_type: Literal["add_recipient", "remove_recipient"],
        number: str,
        from_number: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GroupModifyResponse:
        """
        Add an external participant to, or remove one from, an existing iMessage group
        chat (beta feature). Success is reported only after the change is verified on
        the device: the group's persisted membership changed and Sendblue's participant
        state matches it. Removal requires the group to have at least four total members
        before the operation and does not require the group's creator. Only iMessage
        groups are supported. An account may also add a different active dedicated
        Sendblue line assigned to that same account. That addition requires an explicit
        from_number; company-owned line removal and self-target operations remain
        unsupported.

        Args:
          group_id: Group identifier

          modify_type: Type of modification to perform

          number: External participant to add or remove, in E.164 format (or an iMessage email
              address). An account may also add a different active dedicated Sendblue line
              currently assigned to that same account, with explicit from_number.
              Company-owned line removal, shared lines, and adding the acting line itself are
              not supported.

          from_number: The Sendblue line to act from. It must belong to the account and already be a
              participant of the group. Free API accounts must provide it. It is also required
              for every account-owned line addition. For external-participant changes, other
              accounts may omit it only when exactly one account line participates in the
              group. With no participating account line the request fails with
              `line_not_registered`; with multiple lines it fails with
              `ambiguous_sending_line`. No change is attempted in either case.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/modify-group",
            body=await async_maybe_transform(
                {
                    "group_id": group_id,
                    "modify_type": modify_type,
                    "number": number,
                    "from_number": from_number,
                },
                group_modify_params.GroupModifyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=GroupModifyResponse,
        )

    async def send_message(
        self,
        *,
        from_number: str,
        content: str | Omit = omit,
        group_id: str | Omit = omit,
        media_url: str | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        numbers: SequenceNotStr[str] | Omit = omit,
        reply_to: group_send_message_params.ReplyTo | Omit = omit,
        seat_id: str | Omit = omit,
        text_formatting: Iterable[group_send_message_params.TextFormatting] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageResponse:
        """
        Send a text, single-media, or carousel (`media_urls`) message to a group of
        recipients. Provide at least one of `content`, `media_url`, or `media_urls`.

        Args:
          from_number: **REQUIRED** - The phone number to send from. Must be one of your registered
              Sendblue phone numbers in E.164 format. Without this parameter, the message will
              fail to send.

          content: Message text content

          group_id: Unique identifier for an existing group

          media_url: URL of a single media file to send (mutually exclusive with `media_urls`)

          media_urls: Array of 2–20 HTTPS media URLs to send as a single swipeable iMessage group
              carousel (requires a V3 Mac line; mutually exclusive with `media_url`)

          numbers: Array of recipient phone numbers in E.164 format

          reply_to: Immediate parent of an iMessage inline reply. The target must belong to the same
              account, conversation, and sending line. In a group, any of your lines that is a
              member can also reply to a message another of your lines received or sent. Wait
              until a message you sent has status `SENT` or `DELIVERED` before you reply to
              it.

          seat_id: Optional. Identifies the seat (user) sending the group message so it is
              attributed to a specific rep. Accepts either the seat UUID or the Firebase Auth
              subject. When provided, `sender_email` is auto-populated on the message record
              and webhook payloads. Returns 400 if the seat is not found.

          text_formatting: Optional additive native text styles indexed in UTF-16 code units of the exact
              submitted content. Empty array retains the ordinary plain-text path. Ranges
              cannot split surrogate pairs. Requires an updated V2 Mac worker/native helper,
              macOS 15+ and an existing native iMessage path. Other transports, older
              workers/hosts and AppleScript paths remain plain text; routing and fallback
              policy do not change. Cannot be combined with app_card. Recipient rendering
              requires compatible Apple Messages.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/api/send-group-message",
            body=await async_maybe_transform(
                {
                    "from_number": from_number,
                    "content": content,
                    "group_id": group_id,
                    "media_url": media_url,
                    "media_urls": media_urls,
                    "numbers": numbers,
                    "reply_to": reply_to,
                    "seat_id": seat_id,
                    "text_formatting": text_formatting,
                },
                group_send_message_params.GroupSendMessageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageResponse,
        )


class GroupsResourceWithRawResponse:
    def __init__(self, groups: GroupsResource) -> None:
        self._groups = groups

        self.modify = to_raw_response_wrapper(
            groups.modify,
        )
        self.send_message = to_raw_response_wrapper(
            groups.send_message,
        )


class AsyncGroupsResourceWithRawResponse:
    def __init__(self, groups: AsyncGroupsResource) -> None:
        self._groups = groups

        self.modify = async_to_raw_response_wrapper(
            groups.modify,
        )
        self.send_message = async_to_raw_response_wrapper(
            groups.send_message,
        )


class GroupsResourceWithStreamingResponse:
    def __init__(self, groups: GroupsResource) -> None:
        self._groups = groups

        self.modify = to_streamed_response_wrapper(
            groups.modify,
        )
        self.send_message = to_streamed_response_wrapper(
            groups.send_message,
        )


class AsyncGroupsResourceWithStreamingResponse:
    def __init__(self, groups: AsyncGroupsResource) -> None:
        self._groups = groups

        self.modify = async_to_streamed_response_wrapper(
            groups.modify,
        )
        self.send_message = async_to_streamed_response_wrapper(
            groups.send_message,
        )
