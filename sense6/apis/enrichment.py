from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.company_firmographics_error import CompanyFirmographicsErrorBody, company_firmographics_error_mapper
from ..errors.enrich_people_error import EnrichPeopleErrorBody, enrich_people_error_mapper
from ..models.enrichment_request import EnrichmentRequest, EnrichmentRequestDict
from ..models.enrichment_response import EnrichmentResponse
from ..models.scribe_enrichment_response import ScribeEnrichmentResponse
from ..server.server import Server


class Enrichment:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnrichmentWithRawResponse(client, server, auth)

    def company_firmographics(self, *, request_options: RequestOptionsOrDict | None = None) -> ScribeEnrichmentResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeEnrichmentResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.company_firmographics(request_options=request_options))

    def enrich_people(
        self,
        body: list[EnrichmentRequest | EnrichmentRequestDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EnrichmentResponse:
        """Batch enrich up to 25 contacts per request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Enriched contacts returned.

        Raises:
            ApiError: Unauthorized. Validation error. Rate limit exceeded (default 20 QPS). ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.enrich_people(body, request_options=request_options))

    @property
    def with_raw_response(self) -> EnrichmentWithRawResponse:
        return self._with_raw_response


class AsyncEnrichment:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnrichmentWithRawResponse(client, server, auth)

    async def company_firmographics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScribeEnrichmentResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeEnrichmentResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.company_firmographics(request_options=request_options))

    async def enrich_people(
        self,
        body: list[EnrichmentRequest | EnrichmentRequestDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EnrichmentResponse:
        """Batch enrich up to 25 contacts per request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Enriched contacts returned.

        Raises:
            ApiError: Unauthorized. Validation error. Rate limit exceeded (default 20 QPS). ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.enrich_people(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEnrichmentWithRawResponse:
        return self._with_raw_response


class EnrichmentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def company_firmographics(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeEnrichmentResponse, CompanyFirmographicsErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v1/enrichment/company"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[ScribeEnrichmentResponse],
            error_mapper=company_firmographics_error_mapper,
            request_options=request_options,
        )

    def enrich_people(
        self,
        body: list[EnrichmentRequest | EnrichmentRequestDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EnrichmentResponse, EnrichPeopleErrorBody]:
        """Batch enrich up to 25 contacts per request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/enrichment/people"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[EnrichmentRequest | EnrichmentRequestDict]](body),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[EnrichmentResponse],
            error_mapper=enrich_people_error_mapper,
            request_options=request_options,
        )


class AsyncEnrichmentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def company_firmographics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeEnrichmentResponse, CompanyFirmographicsErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v1/enrichment/company"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[ScribeEnrichmentResponse],
            error_mapper=company_firmographics_error_mapper,
            request_options=request_options,
        )

    async def enrich_people(
        self,
        body: list[EnrichmentRequest | EnrichmentRequestDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EnrichmentResponse, EnrichPeopleErrorBody]:
        """Batch enrich up to 25 contacts per request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/enrichment/people"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[EnrichmentRequest | EnrichmentRequestDict]](body),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[EnrichmentResponse],
            error_mapper=enrich_people_error_mapper,
            request_options=request_options,
        )
