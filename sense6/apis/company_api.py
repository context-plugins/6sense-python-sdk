from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_accounts_list1_error import GetAccountsList1ErrorBody, get_accounts_list1_error_mapper
from ..errors.get_accounts_list_error import GetAccountsListErrorBody, get_accounts_list_error_mapper
from ..errors.get_company_details_error import GetCompanyDetailsErrorBody, get_company_details_error_mapper
from ..errors.get_products_list_error import GetProductsListErrorBody, get_products_list_error_mapper
from ..errors.get_segments1_error import GetSegments1ErrorBody, get_segments1_error_mapper
from ..errors.get_segments_error import GetSegmentsErrorBody, get_segments_error_mapper
from ..errors.validate_segment_error import ValidateSegmentErrorBody, validate_segment_error_mapper
from ..models.company_details_response import CompanyDetailsResponse
from ..models.org_to_segments_response import OrgToSegmentsResponse
from ..models.product_response import ProductResponse
from ..models.segment_accounts_response import SegmentAccountsResponse
from ..server.server import Server


class CompanyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CompanyApiWithRawResponse(client, server, auth)

    def get_accounts_list(
        self, segment_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> SegmentAccountsResponse:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``SegmentAccountsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_accounts_list(segment_id, request_options=request_options))

    def get_accounts_list_1(
        self, segment_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> SegmentAccountsResponse:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``SegmentAccountsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_accounts_list_1(segment_id, request_options=request_options))

    def get_company_details(
        self,
        ip: str,
        *,
        epsilon_cookie: str | None = None,
        x_6s_custom_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CompanyDetailsResponse:
        """Identify a company from an IP address. Returns firmographics, scoring, buying stage, profile fit, and segment
        membership.

        Args:
            ip: Visitor IP address (IPv4 or IPv6).
            epsilon_cookie: 6sense visitor tracking cookie.
            x_6s_custom_id: Custom client-supplied identifier for tracking.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Company identified.

        Raises:
            ApiError: Unauthorized. No company match. Rate limit exceeded. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_company_details(
                ip, epsilon_cookie=epsilon_cookie, x_6s_custom_id=x_6s_custom_id, request_options=request_options
            ),
        )

    def get_products_list(self, *, request_options: RequestOptionsOrDict | None = None) -> ProductResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ProductResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_products_list(request_options=request_options))

    def get_segments(self, *, request_options: RequestOptionsOrDict | None = None) -> OrgToSegmentsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``OrgToSegmentsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_segments(request_options=request_options))

    def get_segments_1(self, *, request_options: RequestOptionsOrDict | None = None) -> OrgToSegmentsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``OrgToSegmentsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_segments_1(request_options=request_options))

    def validate_segment(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.validate_segment(request_options=request_options))

    @property
    def with_raw_response(self) -> CompanyApiWithRawResponse:
        return self._with_raw_response


class AsyncCompanyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCompanyApiWithRawResponse(client, server, auth)

    async def get_accounts_list(
        self, segment_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SegmentAccountsResponse:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``SegmentAccountsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_accounts_list(segment_id, request_options=request_options))

    async def get_accounts_list_1(
        self, segment_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SegmentAccountsResponse:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``SegmentAccountsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_accounts_list_1(segment_id, request_options=request_options))

    async def get_company_details(
        self,
        ip: str,
        *,
        epsilon_cookie: str | None = None,
        x_6s_custom_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CompanyDetailsResponse:
        """Identify a company from an IP address. Returns firmographics, scoring, buying stage, profile fit, and segment
        membership.

        Args:
            ip: Visitor IP address (IPv4 or IPv6).
            epsilon_cookie: 6sense visitor tracking cookie.
            x_6s_custom_id: Custom client-supplied identifier for tracking.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Company identified.

        Raises:
            ApiError: Unauthorized. No company match. Rate limit exceeded. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_company_details(
                ip, epsilon_cookie=epsilon_cookie, x_6s_custom_id=x_6s_custom_id, request_options=request_options
            ),
        )

    async def get_products_list(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ProductResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ProductResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_products_list(request_options=request_options))

    async def get_segments(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> OrgToSegmentsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``OrgToSegmentsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_segments(request_options=request_options))

    async def get_segments_1(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> OrgToSegmentsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``OrgToSegmentsResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_segments_1(request_options=request_options))

    async def validate_segment(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.validate_segment(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCompanyApiWithRawResponse:
        return self._with_raw_response


class CompanyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_accounts_list(
        self, segment_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentAccountsResponse, GetAccountsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/company/v1/segment/{segment_id}"),
            path_params=[param[int]("segment_id", segment_id)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[SegmentAccountsResponse],
            error_mapper=get_accounts_list_error_mapper,
            request_options=request_options,
        )

    def get_accounts_list_1(
        self, segment_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentAccountsResponse, GetAccountsList1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/segment/{segment_id}"),
            path_params=[param[int]("segment_id", segment_id)],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[SegmentAccountsResponse],
            error_mapper=get_accounts_list1_error_mapper,
            request_options=request_options,
        )

    def get_company_details(
        self,
        ip: str,
        *,
        epsilon_cookie: str | None = None,
        x_6s_custom_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CompanyDetailsResponse, GetCompanyDetailsErrorBody]:
        """Identify a company from an IP address. Returns firmographics, scoring, buying stage, profile fit, and segment
        membership.

        Args:
            ip: Visitor IP address (IPv4 or IPv6).
            epsilon_cookie: 6sense visitor tracking cookie.
            x_6s_custom_id: Custom client-supplied identifier for tracking.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/company/details"),
            query_params=[param[str]("ip", ip)],
            headers=[
                param[str | None]("EpsilonCookie", epsilon_cookie),
                param[str | None]("X-6s-CustomID", x_6s_custom_id),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[CompanyDetailsResponse],
            error_mapper=get_company_details_error_mapper,
            request_options=request_options,
        )

    def get_products_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProductResponse, GetProductsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/products"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[ProductResponse],
            error_mapper=get_products_list_error_mapper,
            request_options=request_options,
        )

    def get_segments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OrgToSegmentsResponse, GetSegmentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/company/v1/segments"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OrgToSegmentsResponse],
            error_mapper=get_segments_error_mapper,
            request_options=request_options,
        )

    def get_segments_1(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OrgToSegmentsResponse, GetSegments1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/segments"),
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[OrgToSegmentsResponse],
            error_mapper=get_segments1_error_mapper,
            request_options=request_options,
        )

    def validate_segment(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ValidateSegmentErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/validate_access/segments"),
            auth_scheme=self._auth.api_key,
            decoder=empty_response,
            error_mapper=validate_segment_error_mapper,
            request_options=request_options,
        )


class AsyncCompanyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_accounts_list(
        self, segment_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentAccountsResponse, GetAccountsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/company/v1/segment/{segment_id}"),
            path_params=[param[int]("segment_id", segment_id)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[SegmentAccountsResponse],
            error_mapper=get_accounts_list_error_mapper,
            request_options=request_options,
        )

    async def get_accounts_list_1(
        self, segment_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentAccountsResponse, GetAccountsList1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/segment/{segment_id}"),
            path_params=[param[int]("segment_id", segment_id)],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[SegmentAccountsResponse],
            error_mapper=get_accounts_list1_error_mapper,
            request_options=request_options,
        )

    async def get_company_details(
        self,
        ip: str,
        *,
        epsilon_cookie: str | None = None,
        x_6s_custom_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CompanyDetailsResponse, GetCompanyDetailsErrorBody]:
        """Identify a company from an IP address. Returns firmographics, scoring, buying stage, profile fit, and segment
        membership.

        Args:
            ip: Visitor IP address (IPv4 or IPv6).
            epsilon_cookie: 6sense visitor tracking cookie.
            x_6s_custom_id: Custom client-supplied identifier for tracking.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/company/details"),
            query_params=[param[str]("ip", ip)],
            headers=[
                param[str | None]("EpsilonCookie", epsilon_cookie),
                param[str | None]("X-6s-CustomID", x_6s_custom_id),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[CompanyDetailsResponse],
            error_mapper=get_company_details_error_mapper,
            request_options=request_options,
        )

    async def get_products_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProductResponse, GetProductsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/products"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[ProductResponse],
            error_mapper=get_products_list_error_mapper,
            request_options=request_options,
        )

    async def get_segments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OrgToSegmentsResponse, GetSegmentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/company/v1/segments"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OrgToSegmentsResponse],
            error_mapper=get_segments_error_mapper,
            request_options=request_options,
        )

    async def get_segments_1(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OrgToSegmentsResponse, GetSegments1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/segments"),
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[OrgToSegmentsResponse],
            error_mapper=get_segments1_error_mapper,
            request_options=request_options,
        )

    async def validate_segment(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ValidateSegmentErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/validate_access/segments"),
            auth_scheme=self._auth.api_key,
            decoder=async_empty_response,
            error_mapper=validate_segment_error_mapper,
            request_options=request_options,
        )
