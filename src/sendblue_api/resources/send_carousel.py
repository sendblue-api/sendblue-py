# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

import httpx

from ..types import send_carousel_send_params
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
from ..types.send_carousel_send_response import SendCarouselSendResponse

__all__ = ["SendCarouselResource", "AsyncSendCarouselResource"]


class SendCarouselResource(SyncAPIResource):
    """Operations for sending and managing messages"""

    @cached_property
    def with_raw_response(self) -> SendCarouselResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return SendCarouselResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SendCarouselResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return SendCarouselResourceWithStreamingResponse(self)

    def send(
        self,
        *,
        from_number: str,
        media_urls: SequenceNotStr[str],
        content: str | Omit = omit,
        group_id: str | Omit = omit,
        metadata: object | Omit = omit,
        number: str | Omit = omit,
        numbers: SequenceNotStr[str] | Omit = omit,
        reply_to: send_carousel_send_params.ReplyTo | Omit = omit,
        seat_id: str | Omit = omit,
        send_style: Literal[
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
        | Omit = omit,
        status_callback: str | Omit = omit,
        text_formatting: Iterable[send_carousel_send_params.TextFormatting] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SendCarouselSendResponse:
        """
        Send a swipeable carousel of 2 to 20 HTTPS media URLs to either a single
        recipient (`number`) or an iMessage group (`group_id` or `numbers`). 1:1
        carousels require a V2/V3 Mac line. Group carousels require a V3 Mac line
        (`v3-*`). For sending a single image, use `/api/send-message` or
        `/api/send-group-message` with `media_url` instead.

        Args:
          from_number: Your Sendblue phone number in E.164 format (Mac line for 1:1; V3 Mac line for
              group carousels)

          media_urls: Array of HTTPS image URLs to send as a carousel (2-20 items)

          content: Optional caption; formatting ranges index this exact text.

          group_id: Existing group ID for a group carousel (requires a V3 Mac line; mutually
              exclusive with `number`)

          metadata: Additional metadata to attach to the message

          number: Recipient phone number in E.164 format for a 1:1 carousel (mutually exclusive
              with `group_id`/`numbers`)

          numbers: Array of recipient phone numbers in E.164 format for a group carousel (requires
              a V3 Mac line; mutually exclusive with `number`)

          reply_to: Immediate parent of an iMessage inline reply. The target must belong to the same
              account, conversation, and sending line. In a group, any of your lines that is a
              member can also reply to a message another of your lines received or sent. Wait
              until a message you sent has status `SENT` or `DELIVERED` before you reply to
              it.

          seat_id: Optional. Identifies the seat (user) sending the carousel so it is attributed to
              a specific rep. Accepts either the seat UUID or the Firebase Auth subject. When
              provided, `sender_email` is auto-populated on the message record and webhook
              payloads. Returns 400 if the seat is not found.

          send_style: The iMessage expressive message style

          status_callback: Webhook URL that receives message status updates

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
            "/api/send-carousel",
            body=maybe_transform(
                {
                    "from_number": from_number,
                    "media_urls": media_urls,
                    "content": content,
                    "group_id": group_id,
                    "metadata": metadata,
                    "number": number,
                    "numbers": numbers,
                    "reply_to": reply_to,
                    "seat_id": seat_id,
                    "send_style": send_style,
                    "status_callback": status_callback,
                    "text_formatting": text_formatting,
                },
                send_carousel_send_params.SendCarouselSendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SendCarouselSendResponse,
        )


class AsyncSendCarouselResource(AsyncAPIResource):
    """Operations for sending and managing messages"""

    @cached_property
    def with_raw_response(self) -> AsyncSendCarouselResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return AsyncSendCarouselResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSendCarouselResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return AsyncSendCarouselResourceWithStreamingResponse(self)

    async def send(
        self,
        *,
        from_number: str,
        media_urls: SequenceNotStr[str],
        content: str | Omit = omit,
        group_id: str | Omit = omit,
        metadata: object | Omit = omit,
        number: str | Omit = omit,
        numbers: SequenceNotStr[str] | Omit = omit,
        reply_to: send_carousel_send_params.ReplyTo | Omit = omit,
        seat_id: str | Omit = omit,
        send_style: Literal[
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
        | Omit = omit,
        status_callback: str | Omit = omit,
        text_formatting: Iterable[send_carousel_send_params.TextFormatting] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SendCarouselSendResponse:
        """
        Send a swipeable carousel of 2 to 20 HTTPS media URLs to either a single
        recipient (`number`) or an iMessage group (`group_id` or `numbers`). 1:1
        carousels require a V2/V3 Mac line. Group carousels require a V3 Mac line
        (`v3-*`). For sending a single image, use `/api/send-message` or
        `/api/send-group-message` with `media_url` instead.

        Args:
          from_number: Your Sendblue phone number in E.164 format (Mac line for 1:1; V3 Mac line for
              group carousels)

          media_urls: Array of HTTPS image URLs to send as a carousel (2-20 items)

          content: Optional caption; formatting ranges index this exact text.

          group_id: Existing group ID for a group carousel (requires a V3 Mac line; mutually
              exclusive with `number`)

          metadata: Additional metadata to attach to the message

          number: Recipient phone number in E.164 format for a 1:1 carousel (mutually exclusive
              with `group_id`/`numbers`)

          numbers: Array of recipient phone numbers in E.164 format for a group carousel (requires
              a V3 Mac line; mutually exclusive with `number`)

          reply_to: Immediate parent of an iMessage inline reply. The target must belong to the same
              account, conversation, and sending line. In a group, any of your lines that is a
              member can also reply to a message another of your lines received or sent. Wait
              until a message you sent has status `SENT` or `DELIVERED` before you reply to
              it.

          seat_id: Optional. Identifies the seat (user) sending the carousel so it is attributed to
              a specific rep. Accepts either the seat UUID or the Firebase Auth subject. When
              provided, `sender_email` is auto-populated on the message record and webhook
              payloads. Returns 400 if the seat is not found.

          send_style: The iMessage expressive message style

          status_callback: Webhook URL that receives message status updates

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
            "/api/send-carousel",
            body=await async_maybe_transform(
                {
                    "from_number": from_number,
                    "media_urls": media_urls,
                    "content": content,
                    "group_id": group_id,
                    "metadata": metadata,
                    "number": number,
                    "numbers": numbers,
                    "reply_to": reply_to,
                    "seat_id": seat_id,
                    "send_style": send_style,
                    "status_callback": status_callback,
                    "text_formatting": text_formatting,
                },
                send_carousel_send_params.SendCarouselSendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SendCarouselSendResponse,
        )


class SendCarouselResourceWithRawResponse:
    def __init__(self, send_carousel: SendCarouselResource) -> None:
        self._send_carousel = send_carousel

        self.send = to_raw_response_wrapper(
            send_carousel.send,
        )


class AsyncSendCarouselResourceWithRawResponse:
    def __init__(self, send_carousel: AsyncSendCarouselResource) -> None:
        self._send_carousel = send_carousel

        self.send = async_to_raw_response_wrapper(
            send_carousel.send,
        )


class SendCarouselResourceWithStreamingResponse:
    def __init__(self, send_carousel: SendCarouselResource) -> None:
        self._send_carousel = send_carousel

        self.send = to_streamed_response_wrapper(
            send_carousel.send,
        )


class AsyncSendCarouselResourceWithStreamingResponse:
    def __init__(self, send_carousel: AsyncSendCarouselResource) -> None:
        self._send_carousel = send_carousel

        self.send = async_to_streamed_response_wrapper(
            send_carousel.send,
        )
