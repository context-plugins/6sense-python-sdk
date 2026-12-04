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
    json_decoder,
    param,
    unwrap,
)
from ..errors.score_error import ScoreErrorBody, score_error_mapper
from ..models.scribe_response import ScribeResponse
from ..server.server import Server


class Scoring:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScoringWithRawResponse(client, server, auth)

    def score(self, *, request_options: RequestOptionsOrDict | None = None) -> ScribeResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.score(request_options=request_options))

    @property
    def with_raw_response(self) -> ScoringWithRawResponse:
        return self._with_raw_response


class AsyncScoring:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScoringWithRawResponse(client, server, auth)

    async def score(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ScribeResponse:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ScribeResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.score(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncScoringWithRawResponse:
        return self._with_raw_response


class ScoringWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def score(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeResponse, ScoreErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_scribe_scoring_api("/v1/scoring/people"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[ScribeResponse],
            error_mapper=score_error_mapper,
            request_options=request_options,
        )


class AsyncScoringWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def score(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScribeResponse, ScoreErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_scribe_scoring_api("/v1/scoring/people"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[ScribeResponse],
            error_mapper=score_error_mapper,
            request_options=request_options,
        )
