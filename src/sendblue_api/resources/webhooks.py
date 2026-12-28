# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..types import webhook_create_params, webhook_delete_params, webhook_update_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.webhook_list_response import WebhookListResponse
from ..types.webhook_create_response import WebhookCreateResponse
from ..types.webhook_delete_response import WebhookDeleteResponse
from ..types.webhook_update_response import WebhookUpdateResponse

__all__ = ["WebhooksResource", "AsyncWebhooksResource"]


class WebhooksResource(SyncAPIResource):
    """Operations for managing webhook subscriptions"""

    @cached_property
    def with_raw_response(self) -> WebhooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return WebhooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WebhooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return WebhooksResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        webhooks: SequenceNotStr[webhook_create_params.Webhook],
        global_secret: str | Omit = omit,
        type: Literal[
            "receive",
            "line_blocked",
            "line_assigned",
            "outbound",
            "typing_indicator",
            "call_log",
            "call_completed",
            "inbound_call",
            "contact_profile",
            "voice_memo_transcription",
            "contact_created",
            "seat_created",
            "verify",
            "data_deletion_completed",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookCreateResponse:
        """Add new webhooks to the account.

        Webhooks are appended to existing ones.

        With a line-scoped temporary bearer token, only receive webhooks can be added.
        String webhook URLs are automatically scoped to the token's phone numbers;
        webhook objects must use `sendblue_numbers` within the token's allowed phone
        numbers.

        Args:
          webhooks: Array of webhook URLs or webhook objects

          global_secret: Global secret for webhook signature verification

          type: Type of webhook to add

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/account/webhooks",
            body=maybe_transform(
                {
                    "webhooks": webhooks,
                    "global_secret": global_secret,
                    "type": type,
                },
                webhook_create_params.WebhookCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookCreateResponse,
        )

    def update(
        self,
        *,
        webhooks: webhook_update_params.Webhooks,
        confirmed_signing_mode: Literal["legacy", "raw_body_sha256"] | Omit = omit,
        expected_revision: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookUpdateResponse:
        """
        Without expectedRevision, replace all subscriptions including omitted types.
        Self-service mode changes require an unrestricted live credential, the revision
        from GET and a matching confirmedSigningMode. Leave the mode unchanged on edits.
        Keep all intended subscriptions and signing keys, including any legacy account
        secret returned by GET. Omitting a fallback key can leave destinations unsigned.
        With expectedRevision, reject stale edits and retain unrecognized stored fields.
        A Verify-only update preserves other subscriptions.

        Args:
          confirmed_signing_mode: For a deliberate self-service switch only. Requires expectedRevision and the
              same webhooks.signingMode. New self-service raw activations require a global
              signing key.

          expected_revision: Optional webhook revision from GET. Omit for unconditional replacement.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/api/account/webhooks",
            body=maybe_transform(
                {
                    "webhooks": webhooks,
                    "confirmed_signing_mode": confirmed_signing_mode,
                    "expected_revision": expected_revision,
                },
                webhook_update_params.WebhookUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookUpdateResponse,
        )

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookListResponse:
        """
        Get webhooks configured for the authenticated account.

        With a line-scoped temporary bearer token, this returns receive webhooks for the
        token's phone numbers.
        """
        return self._get(
            "/api/account/webhooks",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookListResponse,
        )

    def delete(
        self,
        *,
        webhooks: SequenceNotStr[str],
        type: Literal[
            "receive",
            "line_blocked",
            "line_assigned",
            "outbound",
            "typing_indicator",
            "call_log",
            "call_completed",
            "inbound_call",
            "contact_profile",
            "voice_memo_transcription",
            "contact_created",
            "seat_created",
            "verify",
            "data_deletion_completed",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookDeleteResponse:
        """
        Delete specific webhooks from the account.

        With a line-scoped temporary bearer token, this can only remove receive webhooks
        for the token's phone numbers.

        Args:
          webhooks: Array of webhook URLs to delete

          type: Type of webhook to delete from

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._delete(
            "/api/account/webhooks",
            body=maybe_transform(
                {
                    "webhooks": webhooks,
                    "type": type,
                },
                webhook_delete_params.WebhookDeleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookDeleteResponse,
        )


class AsyncWebhooksResource(AsyncAPIResource):
    """Operations for managing webhook subscriptions"""

    @cached_property
    def with_raw_response(self) -> AsyncWebhooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return AsyncWebhooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWebhooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return AsyncWebhooksResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        webhooks: SequenceNotStr[webhook_create_params.Webhook],
        global_secret: str | Omit = omit,
        type: Literal[
            "receive",
            "line_blocked",
            "line_assigned",
            "outbound",
            "typing_indicator",
            "call_log",
            "call_completed",
            "inbound_call",
            "contact_profile",
            "voice_memo_transcription",
            "contact_created",
            "seat_created",
            "verify",
            "data_deletion_completed",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookCreateResponse:
        """Add new webhooks to the account.

        Webhooks are appended to existing ones.

        With a line-scoped temporary bearer token, only receive webhooks can be added.
        String webhook URLs are automatically scoped to the token's phone numbers;
        webhook objects must use `sendblue_numbers` within the token's allowed phone
        numbers.

        Args:
          webhooks: Array of webhook URLs or webhook objects

          global_secret: Global secret for webhook signature verification

          type: Type of webhook to add

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/account/webhooks",
            body=await async_maybe_transform(
                {
                    "webhooks": webhooks,
                    "global_secret": global_secret,
                    "type": type,
                },
                webhook_create_params.WebhookCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookCreateResponse,
        )

    async def update(
        self,
        *,
        webhooks: webhook_update_params.Webhooks,
        confirmed_signing_mode: Literal["legacy", "raw_body_sha256"] | Omit = omit,
        expected_revision: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookUpdateResponse:
        """
        Without expectedRevision, replace all subscriptions including omitted types.
        Self-service mode changes require an unrestricted live credential, the revision
        from GET and a matching confirmedSigningMode. Leave the mode unchanged on edits.
        Keep all intended subscriptions and signing keys, including any legacy account
        secret returned by GET. Omitting a fallback key can leave destinations unsigned.
        With expectedRevision, reject stale edits and retain unrecognized stored fields.
        A Verify-only update preserves other subscriptions.

        Args:
          confirmed_signing_mode: For a deliberate self-service switch only. Requires expectedRevision and the
              same webhooks.signingMode. New self-service raw activations require a global
              signing key.

          expected_revision: Optional webhook revision from GET. Omit for unconditional replacement.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/api/account/webhooks",
            body=await async_maybe_transform(
                {
                    "webhooks": webhooks,
                    "confirmed_signing_mode": confirmed_signing_mode,
                    "expected_revision": expected_revision,
                },
                webhook_update_params.WebhookUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookUpdateResponse,
        )

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookListResponse:
        """
        Get webhooks configured for the authenticated account.

        With a line-scoped temporary bearer token, this returns receive webhooks for the
        token's phone numbers.
        """
        return await self._get(
            "/api/account/webhooks",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookListResponse,
        )

    async def delete(
        self,
        *,
        webhooks: SequenceNotStr[str],
        type: Literal[
            "receive",
            "line_blocked",
            "line_assigned",
            "outbound",
            "typing_indicator",
            "call_log",
            "call_completed",
            "inbound_call",
            "contact_profile",
            "voice_memo_transcription",
            "contact_created",
            "seat_created",
            "verify",
            "data_deletion_completed",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WebhookDeleteResponse:
        """
        Delete specific webhooks from the account.

        With a line-scoped temporary bearer token, this can only remove receive webhooks
        for the token's phone numbers.

        Args:
          webhooks: Array of webhook URLs to delete

          type: Type of webhook to delete from

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._delete(
            "/api/account/webhooks",
            body=await async_maybe_transform(
                {
                    "webhooks": webhooks,
                    "type": type,
                },
                webhook_delete_params.WebhookDeleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WebhookDeleteResponse,
        )


class WebhooksResourceWithRawResponse:
    def __init__(self, webhooks: WebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = to_raw_response_wrapper(
            webhooks.create,
        )
        self.update = to_raw_response_wrapper(
            webhooks.update,
        )
        self.list = to_raw_response_wrapper(
            webhooks.list,
        )
        self.delete = to_raw_response_wrapper(
            webhooks.delete,
        )


class AsyncWebhooksResourceWithRawResponse:
    def __init__(self, webhooks: AsyncWebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = async_to_raw_response_wrapper(
            webhooks.create,
        )
        self.update = async_to_raw_response_wrapper(
            webhooks.update,
        )
        self.list = async_to_raw_response_wrapper(
            webhooks.list,
        )
        self.delete = async_to_raw_response_wrapper(
            webhooks.delete,
        )


class WebhooksResourceWithStreamingResponse:
    def __init__(self, webhooks: WebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = to_streamed_response_wrapper(
            webhooks.create,
        )
        self.update = to_streamed_response_wrapper(
            webhooks.update,
        )
        self.list = to_streamed_response_wrapper(
            webhooks.list,
        )
        self.delete = to_streamed_response_wrapper(
            webhooks.delete,
        )


class AsyncWebhooksResourceWithStreamingResponse:
    def __init__(self, webhooks: AsyncWebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = async_to_streamed_response_wrapper(
            webhooks.create,
        )
        self.update = async_to_streamed_response_wrapper(
            webhooks.update,
        )
        self.list = async_to_streamed_response_wrapper(
            webhooks.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            webhooks.delete,
        )
