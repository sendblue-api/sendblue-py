# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from sendblue_api import SendblueAPI, AsyncSendblueAPI
from sendblue_api.types import (
    LookupLookupNumberResponse,
    LookupCheckCapabilitiesResponse,
    LookupCheckRcsAvailabilityResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestLookups:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_check_capabilities(self, client: SendblueAPI) -> None:
        lookup = client.lookups.check_capabilities(
            number="+14155550100",
        )
        assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_check_capabilities_with_all_params(self, client: SendblueAPI) -> None:
        lookup = client.lookups.check_capabilities(
            number="+14155550100",
            from_number="+14155550101",
        )
        assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_check_capabilities(self, client: SendblueAPI) -> None:
        response = client.lookups.with_raw_response.check_capabilities(
            number="+14155550100",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        lookup = response.parse()
        assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_check_capabilities(self, client: SendblueAPI) -> None:
        with client.lookups.with_streaming_response.check_capabilities(
            number="+14155550100",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            lookup = response.parse()
            assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_check_rcs_availability(self, client: SendblueAPI) -> None:
        lookup = client.lookups.check_rcs_availability(
            from_number="+14155550101",
            number="+14155550100",
        )
        assert_matches_type(LookupCheckRcsAvailabilityResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_check_rcs_availability(self, client: SendblueAPI) -> None:
        response = client.lookups.with_raw_response.check_rcs_availability(
            from_number="+14155550101",
            number="+14155550100",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        lookup = response.parse()
        assert_matches_type(LookupCheckRcsAvailabilityResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_check_rcs_availability(self, client: SendblueAPI) -> None:
        with client.lookups.with_streaming_response.check_rcs_availability(
            from_number="+14155550101",
            number="+14155550100",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            lookup = response.parse()
            assert_matches_type(LookupCheckRcsAvailabilityResponse, lookup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_lookup_number(self, client: SendblueAPI) -> None:
        lookup = client.lookups.lookup_number(
            number="+19999999999",
        )
        assert_matches_type(LookupLookupNumberResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_lookup_number(self, client: SendblueAPI) -> None:
        response = client.lookups.with_raw_response.lookup_number(
            number="+19999999999",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        lookup = response.parse()
        assert_matches_type(LookupLookupNumberResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_lookup_number(self, client: SendblueAPI) -> None:
        with client.lookups.with_streaming_response.lookup_number(
            number="+19999999999",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            lookup = response.parse()
            assert_matches_type(LookupLookupNumberResponse, lookup, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncLookups:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_check_capabilities(self, async_client: AsyncSendblueAPI) -> None:
        lookup = await async_client.lookups.check_capabilities(
            number="+14155550100",
        )
        assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_check_capabilities_with_all_params(self, async_client: AsyncSendblueAPI) -> None:
        lookup = await async_client.lookups.check_capabilities(
            number="+14155550100",
            from_number="+14155550101",
        )
        assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_check_capabilities(self, async_client: AsyncSendblueAPI) -> None:
        response = await async_client.lookups.with_raw_response.check_capabilities(
            number="+14155550100",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        lookup = await response.parse()
        assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_check_capabilities(self, async_client: AsyncSendblueAPI) -> None:
        async with async_client.lookups.with_streaming_response.check_capabilities(
            number="+14155550100",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            lookup = await response.parse()
            assert_matches_type(LookupCheckCapabilitiesResponse, lookup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_check_rcs_availability(self, async_client: AsyncSendblueAPI) -> None:
        lookup = await async_client.lookups.check_rcs_availability(
            from_number="+14155550101",
            number="+14155550100",
        )
        assert_matches_type(LookupCheckRcsAvailabilityResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_check_rcs_availability(self, async_client: AsyncSendblueAPI) -> None:
        response = await async_client.lookups.with_raw_response.check_rcs_availability(
            from_number="+14155550101",
            number="+14155550100",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        lookup = await response.parse()
        assert_matches_type(LookupCheckRcsAvailabilityResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_check_rcs_availability(self, async_client: AsyncSendblueAPI) -> None:
        async with async_client.lookups.with_streaming_response.check_rcs_availability(
            from_number="+14155550101",
            number="+14155550100",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            lookup = await response.parse()
            assert_matches_type(LookupCheckRcsAvailabilityResponse, lookup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_lookup_number(self, async_client: AsyncSendblueAPI) -> None:
        lookup = await async_client.lookups.lookup_number(
            number="+19999999999",
        )
        assert_matches_type(LookupLookupNumberResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_lookup_number(self, async_client: AsyncSendblueAPI) -> None:
        response = await async_client.lookups.with_raw_response.lookup_number(
            number="+19999999999",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        lookup = await response.parse()
        assert_matches_type(LookupLookupNumberResponse, lookup, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_lookup_number(self, async_client: AsyncSendblueAPI) -> None:
        async with async_client.lookups.with_streaming_response.lookup_number(
            number="+19999999999",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            lookup = await response.parse()
            assert_matches_type(LookupLookupNumberResponse, lookup, path=["response"])

        assert cast(Any, response.is_closed) is True
