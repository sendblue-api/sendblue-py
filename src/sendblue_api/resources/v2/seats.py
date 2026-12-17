# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ...types.v2 import seat_list_params, seat_count_params, seat_create_params, seat_update_params
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.v2.seat_list_response import SeatListResponse
from ...types.v2.seat_count_response import SeatCountResponse
from ...types.v2.seat_create_response import SeatCreateResponse
from ...types.v2.seat_update_response import SeatUpdateResponse
from ...types.v2.seat_retrieve_response import SeatRetrieveResponse

__all__ = ["SeatsResource", "AsyncSeatsResource"]


class SeatsResource(SyncAPIResource):
    """Look up teammates for message attribution.

    Enabled companies can create members and manage individual call forwarding.
    """

    @cached_property
    def with_raw_response(self) -> SeatsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return SeatsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SeatsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return SeatsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        email: str,
        idempotency_key: str,
        forwarding_number: str | Omit = omit,
        role: Literal["member"] | Omit = omit,
        send_invitation: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatCreateResponse:
        """Seat writes are disabled by default.

        Use the current live API keys for an
        enabled company. Send an `Idempotency-Key` UUID. Save it with the request and
        reuse it for retries. Create one member, optionally set their call forwarding
        number, and choose whether to send an invitation email. The seat can exist even
        if email delivery fails. Use the returned `seat_id` for later changes.

        Args:
          forwarding_number: Individual forwarding destination in E.164 format. Omit to leave it unset.

          send_invitation: Set to false to create the seat without sending an invitation email.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return self._post(
            "/api/v2/seats",
            body=maybe_transform(
                {
                    "email": email,
                    "forwarding_number": forwarding_number,
                    "role": role,
                    "send_invitation": send_invitation,
                },
                seat_create_params.SeatCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SeatCreateResponse,
        )

    def retrieve(
        self,
        seat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatRetrieveResponse:
        """Retrieve a single seat by either its UUID or its Firebase Auth subject.

        Both
        identifiers resolve to the same seat.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not seat_id:
            raise ValueError(f"Expected a non-empty value for `seat_id` but received {seat_id!r}")
        return self._get(
            path_template("/api/v2/seats/{seat_id}", seat_id=seat_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SeatRetrieveResponse,
        )

    def update(
        self,
        seat_id: str,
        *,
        forwarding_number: Optional[str],
        idempotency_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatUpdateResponse:
        """Seat writes are disabled by default.

        Use the current live API keys for an
        enabled company. Send an `Idempotency-Key` UUID. Save it with the request and
        reuse it for retries. This changes the destination for calls routed to the
        assigned teammate. It leaves the Sendblue line's fallback number and the
        company's forwarding settings unchanged.

        Args:
          forwarding_number: Use E.164 format to set the destination or JSON null to clear it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not seat_id:
            raise ValueError(f"Expected a non-empty value for `seat_id` but received {seat_id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return self._patch(
            path_template("/api/v2/seats/{seat_id}", seat_id=seat_id),
            body=maybe_transform({"forwarding_number": forwarding_number}, seat_update_params.SeatUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SeatUpdateResponse,
        )

    def list(
        self,
        *,
        email: str | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatListResponse:
        """Retrieve a list of seats (users) for the authenticated company.

        Use the returned
        `seat_id` values when sending messages with the `seat_id` parameter to attribute
        activity to a specific rep.

        Args:
          email: Optional exact-match filter on seat email

          limit: Maximum number of seats to return

          offset: Number of seats to skip

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/seats",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "email": email,
                        "limit": limit,
                        "offset": offset,
                    },
                    seat_list_params.SeatListParams,
                ),
            ),
            cast_to=SeatListResponse,
        )

    def count(
        self,
        *,
        email: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatCountResponse:
        """
        Returns the number of seats for the authenticated company.

        Args:
          email: Optional exact-match filter on seat email

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/seats/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"email": email}, seat_count_params.SeatCountParams),
            ),
            cast_to=SeatCountResponse,
        )


class AsyncSeatsResource(AsyncAPIResource):
    """Look up teammates for message attribution.

    Enabled companies can create members and manage individual call forwarding.
    """

    @cached_property
    def with_raw_response(self) -> AsyncSeatsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return AsyncSeatsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSeatsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return AsyncSeatsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        email: str,
        idempotency_key: str,
        forwarding_number: str | Omit = omit,
        role: Literal["member"] | Omit = omit,
        send_invitation: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatCreateResponse:
        """Seat writes are disabled by default.

        Use the current live API keys for an
        enabled company. Send an `Idempotency-Key` UUID. Save it with the request and
        reuse it for retries. Create one member, optionally set their call forwarding
        number, and choose whether to send an invitation email. The seat can exist even
        if email delivery fails. Use the returned `seat_id` for later changes.

        Args:
          forwarding_number: Individual forwarding destination in E.164 format. Omit to leave it unset.

          send_invitation: Set to false to create the seat without sending an invitation email.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return await self._post(
            "/api/v2/seats",
            body=await async_maybe_transform(
                {
                    "email": email,
                    "forwarding_number": forwarding_number,
                    "role": role,
                    "send_invitation": send_invitation,
                },
                seat_create_params.SeatCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SeatCreateResponse,
        )

    async def retrieve(
        self,
        seat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatRetrieveResponse:
        """Retrieve a single seat by either its UUID or its Firebase Auth subject.

        Both
        identifiers resolve to the same seat.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not seat_id:
            raise ValueError(f"Expected a non-empty value for `seat_id` but received {seat_id!r}")
        return await self._get(
            path_template("/api/v2/seats/{seat_id}", seat_id=seat_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SeatRetrieveResponse,
        )

    async def update(
        self,
        seat_id: str,
        *,
        forwarding_number: Optional[str],
        idempotency_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatUpdateResponse:
        """Seat writes are disabled by default.

        Use the current live API keys for an
        enabled company. Send an `Idempotency-Key` UUID. Save it with the request and
        reuse it for retries. This changes the destination for calls routed to the
        assigned teammate. It leaves the Sendblue line's fallback number and the
        company's forwarding settings unchanged.

        Args:
          forwarding_number: Use E.164 format to set the destination or JSON null to clear it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not seat_id:
            raise ValueError(f"Expected a non-empty value for `seat_id` but received {seat_id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return await self._patch(
            path_template("/api/v2/seats/{seat_id}", seat_id=seat_id),
            body=await async_maybe_transform(
                {"forwarding_number": forwarding_number}, seat_update_params.SeatUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SeatUpdateResponse,
        )

    async def list(
        self,
        *,
        email: str | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatListResponse:
        """Retrieve a list of seats (users) for the authenticated company.

        Use the returned
        `seat_id` values when sending messages with the `seat_id` parameter to attribute
        activity to a specific rep.

        Args:
          email: Optional exact-match filter on seat email

          limit: Maximum number of seats to return

          offset: Number of seats to skip

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/seats",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "email": email,
                        "limit": limit,
                        "offset": offset,
                    },
                    seat_list_params.SeatListParams,
                ),
            ),
            cast_to=SeatListResponse,
        )

    async def count(
        self,
        *,
        email: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SeatCountResponse:
        """
        Returns the number of seats for the authenticated company.

        Args:
          email: Optional exact-match filter on seat email

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/seats/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"email": email}, seat_count_params.SeatCountParams),
            ),
            cast_to=SeatCountResponse,
        )


class SeatsResourceWithRawResponse:
    def __init__(self, seats: SeatsResource) -> None:
        self._seats = seats

        self.create = to_raw_response_wrapper(
            seats.create,
        )
        self.retrieve = to_raw_response_wrapper(
            seats.retrieve,
        )
        self.update = to_raw_response_wrapper(
            seats.update,
        )
        self.list = to_raw_response_wrapper(
            seats.list,
        )
        self.count = to_raw_response_wrapper(
            seats.count,
        )


class AsyncSeatsResourceWithRawResponse:
    def __init__(self, seats: AsyncSeatsResource) -> None:
        self._seats = seats

        self.create = async_to_raw_response_wrapper(
            seats.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            seats.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            seats.update,
        )
        self.list = async_to_raw_response_wrapper(
            seats.list,
        )
        self.count = async_to_raw_response_wrapper(
            seats.count,
        )


class SeatsResourceWithStreamingResponse:
    def __init__(self, seats: SeatsResource) -> None:
        self._seats = seats

        self.create = to_streamed_response_wrapper(
            seats.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            seats.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            seats.update,
        )
        self.list = to_streamed_response_wrapper(
            seats.list,
        )
        self.count = to_streamed_response_wrapper(
            seats.count,
        )


class AsyncSeatsResourceWithStreamingResponse:
    def __init__(self, seats: AsyncSeatsResource) -> None:
        self._seats = seats

        self.create = async_to_streamed_response_wrapper(
            seats.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            seats.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            seats.update,
        )
        self.list = async_to_streamed_response_wrapper(
            seats.list,
        )
        self.count = async_to_streamed_response_wrapper(
            seats.count,
        )
