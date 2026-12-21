# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import lookup_lookup_number_params, lookup_check_capabilities_params, lookup_check_rcs_availability_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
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
from ..types.lookup_lookup_number_response import LookupLookupNumberResponse
from ..types.lookup_check_capabilities_response import LookupCheckCapabilitiesResponse
from ..types.lookup_check_rcs_availability_response import LookupCheckRcsAvailabilityResponse

__all__ = ["LookupsResource", "AsyncLookupsResource"]


class LookupsResource(SyncAPIResource):
    """Operations for looking up service availability for phone numbers"""

    @cached_property
    def with_raw_response(self) -> LookupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return LookupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> LookupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return LookupsResourceWithStreamingResponse(self)

    def check_capabilities(
        self,
        *,
        number: str,
        from_number: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LookupCheckCapabilitiesResponse:
        """
        Check both services on one eligible sending line without sending a message.
        Supply from_number to use your dedicated line. A line-scoped temporary token
        must specify a permitted line. Without from_number, the check uses your sole
        dedicated line. For accounts with zero or multiple dedicated lines, Sendblue
        samples an eligible fleet line and returns null for from_number. A selected line
        is never replaced on failure. Each admitted request consumes one lookup. A null
        service result means unknown. Neither a positive result nor the timestamp
        guarantees delivery.

        Args:
          number: Recipient phone number in E.164 format.

          from_number: Dedicated Sendblue number in E.164 format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/check-capabilities",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "number": number,
                        "from_number": from_number,
                    },
                    lookup_check_capabilities_params.LookupCheckCapabilitiesParams,
                ),
            ),
            cast_to=LookupCheckCapabilitiesResponse,
        )

    def check_rcs_availability(
        self,
        *,
        from_number: str,
        number: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LookupCheckRcsAvailabilityResponse:
        """Ask the specified line whether the recipient is reachable over RCS.

        A negative
        result returns false. A failed lookup leaves reachability unknown. Each admitted
        request consumes one lookup. This check does not send a message or set the
        service for a future send.

        Args:
          from_number: Dedicated Sendblue number in E.164 format.

          number: Recipient phone number in E.164 format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/check-rcs-availability",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "from_number": from_number,
                        "number": number,
                    },
                    lookup_check_rcs_availability_params.LookupCheckRcsAvailabilityParams,
                ),
            ),
            cast_to=LookupCheckRcsAvailabilityResponse,
        )

    def lookup_number(
        self,
        *,
        number: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LookupLookupNumberResponse:
        """Check iMessage support for a phone number or email address.

        A successful result
        does not guarantee delivery. For email addresses, SMS means iMessage was not
        detected; it does not mean the address can receive SMS. The from_number query
        parameter does not select a sending line for this endpoint. Email results
        indicating no iMessage support are not cached. An inconclusive lookup returns a
        retryable error. Limit retries and use backoff after an inconclusive response. A
        lookup does not guarantee that upstream availability data was freshly refreshed.

        Args:
          number: The phone number in E.164 format or email address to evaluate

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/evaluate-service",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"number": number}, lookup_lookup_number_params.LookupLookupNumberParams),
            ),
            cast_to=LookupLookupNumberResponse,
        )


class AsyncLookupsResource(AsyncAPIResource):
    """Operations for looking up service availability for phone numbers"""

    @cached_property
    def with_raw_response(self) -> AsyncLookupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#accessing-raw-response-data-eg-headers
        """
        return AsyncLookupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncLookupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sendblue-api/sendblue-py#with_streaming_response
        """
        return AsyncLookupsResourceWithStreamingResponse(self)

    async def check_capabilities(
        self,
        *,
        number: str,
        from_number: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LookupCheckCapabilitiesResponse:
        """
        Check both services on one eligible sending line without sending a message.
        Supply from_number to use your dedicated line. A line-scoped temporary token
        must specify a permitted line. Without from_number, the check uses your sole
        dedicated line. For accounts with zero or multiple dedicated lines, Sendblue
        samples an eligible fleet line and returns null for from_number. A selected line
        is never replaced on failure. Each admitted request consumes one lookup. A null
        service result means unknown. Neither a positive result nor the timestamp
        guarantees delivery.

        Args:
          number: Recipient phone number in E.164 format.

          from_number: Dedicated Sendblue number in E.164 format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/check-capabilities",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "number": number,
                        "from_number": from_number,
                    },
                    lookup_check_capabilities_params.LookupCheckCapabilitiesParams,
                ),
            ),
            cast_to=LookupCheckCapabilitiesResponse,
        )

    async def check_rcs_availability(
        self,
        *,
        from_number: str,
        number: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LookupCheckRcsAvailabilityResponse:
        """Ask the specified line whether the recipient is reachable over RCS.

        A negative
        result returns false. A failed lookup leaves reachability unknown. Each admitted
        request consumes one lookup. This check does not send a message or set the
        service for a future send.

        Args:
          from_number: Dedicated Sendblue number in E.164 format.

          number: Recipient phone number in E.164 format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/check-rcs-availability",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "from_number": from_number,
                        "number": number,
                    },
                    lookup_check_rcs_availability_params.LookupCheckRcsAvailabilityParams,
                ),
            ),
            cast_to=LookupCheckRcsAvailabilityResponse,
        )

    async def lookup_number(
        self,
        *,
        number: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LookupLookupNumberResponse:
        """Check iMessage support for a phone number or email address.

        A successful result
        does not guarantee delivery. For email addresses, SMS means iMessage was not
        detected; it does not mean the address can receive SMS. The from_number query
        parameter does not select a sending line for this endpoint. Email results
        indicating no iMessage support are not cached. An inconclusive lookup returns a
        retryable error. Limit retries and use backoff after an inconclusive response. A
        lookup does not guarantee that upstream availability data was freshly refreshed.

        Args:
          number: The phone number in E.164 format or email address to evaluate

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/evaluate-service",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"number": number}, lookup_lookup_number_params.LookupLookupNumberParams
                ),
            ),
            cast_to=LookupLookupNumberResponse,
        )


class LookupsResourceWithRawResponse:
    def __init__(self, lookups: LookupsResource) -> None:
        self._lookups = lookups

        self.check_capabilities = to_raw_response_wrapper(
            lookups.check_capabilities,
        )
        self.check_rcs_availability = to_raw_response_wrapper(
            lookups.check_rcs_availability,
        )
        self.lookup_number = to_raw_response_wrapper(
            lookups.lookup_number,
        )


class AsyncLookupsResourceWithRawResponse:
    def __init__(self, lookups: AsyncLookupsResource) -> None:
        self._lookups = lookups

        self.check_capabilities = async_to_raw_response_wrapper(
            lookups.check_capabilities,
        )
        self.check_rcs_availability = async_to_raw_response_wrapper(
            lookups.check_rcs_availability,
        )
        self.lookup_number = async_to_raw_response_wrapper(
            lookups.lookup_number,
        )


class LookupsResourceWithStreamingResponse:
    def __init__(self, lookups: LookupsResource) -> None:
        self._lookups = lookups

        self.check_capabilities = to_streamed_response_wrapper(
            lookups.check_capabilities,
        )
        self.check_rcs_availability = to_streamed_response_wrapper(
            lookups.check_rcs_availability,
        )
        self.lookup_number = to_streamed_response_wrapper(
            lookups.lookup_number,
        )


class AsyncLookupsResourceWithStreamingResponse:
    def __init__(self, lookups: AsyncLookupsResource) -> None:
        self._lookups = lookups

        self.check_capabilities = async_to_streamed_response_wrapper(
            lookups.check_capabilities,
        )
        self.check_rcs_availability = async_to_streamed_response_wrapper(
            lookups.check_rcs_availability,
        )
        self.lookup_number = async_to_streamed_response_wrapper(
            lookups.lookup_number,
        )
