from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.get_enrichment_error import GetEnrichmentErrorBody, get_enrichment_error_mapper
from ..errors.get_score_and_enrichment_error import (
    GetScoreAndEnrichmentErrorBody,
    get_score_and_enrichment_error_mapper,
)
from ..errors.get_score_error import GetScoreErrorBody, get_score_error_mapper
from ..errors.score_v2_error import ScoreV2ErrorBody, score_v2_error_mapper
from ..models.people_search_request import PeopleSearchRequest, PeopleSearchRequestDict
from ..models.people_search_response import PeopleSearchResponse
from ..models.scribe_enrichment_response import ScribeEnrichmentResponse
from ..models.scribe_response import ScribeResponse
from ..models.scribe_score_response import ScribeScoreResponse
from ..server.server import Server


class People:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PeopleWithRawResponse(client, server, auth)

    def get_enrichment(self, *, request_options: RequestOptionsOrDict | None = None) -> ScribeEnrichmentResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeEnrichmentResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_enrichment(request_options=request_options))

    def get_score(self, *, request_options: RequestOptionsOrDict | None = None) -> ScribeScoreResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeScoreResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_score(request_options=request_options))

    def get_score_and_enrichment(self, *, request_options: RequestOptionsOrDict | None = None) -> ScribeResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_score_and_enrichment(request_options=request_options))

    def get_search_dictionary(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Returns valid filter values for job title, function, level, industry, and other facets.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Dictionary returned.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_search_dictionary(request_options=request_options))

    def score_v2(self, *, request_options: RequestOptionsOrDict | None = None) -> ScribeResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.score_v2(request_options=request_options))

    def search_people(
        self,
        body: PeopleSearchRequest | PeopleSearchRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PeopleSearchResponse:
        """Returns contact profiles matching the supplied domain and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Search results returned.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.search_people(body, request_options=request_options))

    @property
    def with_raw_response(self) -> PeopleWithRawResponse:
        return self._with_raw_response


class AsyncPeople:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPeopleWithRawResponse(client, server, auth)

    async def get_enrichment(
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
        return unwrap(await self._with_raw_response.get_enrichment(request_options=request_options))

    async def get_score(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ScribeScoreResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeScoreResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_score(request_options=request_options))

    async def get_score_and_enrichment(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScribeResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_score_and_enrichment(request_options=request_options))

    async def get_search_dictionary(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Returns valid filter values for job title, function, level, industry, and other facets.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Dictionary returned.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_search_dictionary(request_options=request_options))

    async def score_v2(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ScribeResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.score_v2(request_options=request_options))

    async def search_people(
        self,
        body: PeopleSearchRequest | PeopleSearchRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PeopleSearchResponse:
        """Returns contact profiles matching the supplied domain and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Search results returned.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.search_people(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPeopleWithRawResponse:
        return self._with_raw_response


class PeopleWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_enrichment(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeEnrichmentResponse, GetEnrichmentErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/enrichment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[ScribeEnrichmentResponse],
            error_mapper=get_enrichment_error_mapper,
            request_options=request_options,
        )

    def get_score(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeScoreResponse, GetScoreErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/score"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[ScribeScoreResponse],
            error_mapper=get_score_error_mapper,
            request_options=request_options,
        )

    def get_score_and_enrichment(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeResponse, GetScoreAndEnrichmentErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/full"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[ScribeResponse],
            error_mapper=get_score_and_enrichment_error_mapper,
            request_options=request_options,
        )

    def get_search_dictionary(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Returns valid filter values for job title, function, level, industry, and other facets.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/search/dictionary"),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def score_v2(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeResponse, ScoreV2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=json_decoder[ScribeResponse],
            error_mapper=score_v2_error_mapper,
            request_options=request_options,
        )

    def search_people(
        self,
        body: PeopleSearchRequest | PeopleSearchRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PeopleSearchResponse, RawError]:
        """Returns contact profiles matching the supplied domain and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PeopleSearchRequest | PeopleSearchRequestDict](body),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[PeopleSearchResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncPeopleWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_enrichment(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeEnrichmentResponse, GetEnrichmentErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/enrichment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[ScribeEnrichmentResponse],
            error_mapper=get_enrichment_error_mapper,
            request_options=request_options,
        )

    async def get_score(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeScoreResponse, GetScoreErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/score"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[ScribeScoreResponse],
            error_mapper=get_score_error_mapper,
            request_options=request_options,
        )

    async def get_score_and_enrichment(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeResponse, GetScoreAndEnrichmentErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/full"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[ScribeResponse],
            error_mapper=get_score_and_enrichment_error_mapper,
            request_options=request_options,
        )

    async def get_search_dictionary(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Returns valid filter values for job title, function, level, industry, and other facets.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/search/dictionary"),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def score_v2(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeResponse, ScoreV2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key,
            decoder=async_json_decoder[ScribeResponse],
            error_mapper=score_v2_error_mapper,
            request_options=request_options,
        )

    async def search_people(
        self,
        body: PeopleSearchRequest | PeopleSearchRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PeopleSearchResponse, RawError]:
        """Returns contact profiles matching the supplied domain and filters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_6sense_enrichment_api("/v2/people/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PeopleSearchRequest | PeopleSearchRequestDict](body),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[PeopleSearchResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
