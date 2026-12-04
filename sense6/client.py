from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.company_api import CompanyApi
from .apis.enrichment import Enrichment
from .apis.people import People
from .apis.scoring import Scoring
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseSense6Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class Sense6Client(BaseSense6Client[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        token_auth: str | Callable[[], str] | None = None,
        api_key: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "Sense6Client/1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if token_auth is None:
            token_auth = os.environ.get("SENSE6_TOKEN_AUTH", "").strip() or None
        if api_key is None:
            api_key = os.environ.get("SENSE6_API_KEY", "").strip() or None
        self._auth = AuthSchemes(
            token_auth=(
                ApiKeyHeaderScheme("Authorization", token_auth)
                if token_auth is not None
                else UnconfiguredAuthScheme("token_auth")
            ),
            api_key=(
                ApiKeyHeaderScheme("Authorization", api_key)
                if api_key is not None
                else UnconfiguredAuthScheme("api_key")
            ),
        )

    @cached_property
    def company_api(self) -> CompanyApi:
        return CompanyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def enrichment(self) -> Enrichment:
        return Enrichment(self._raw_client, self._server, self._auth)

    @cached_property
    def people(self) -> People:
        return People(self._raw_client, self._server, self._auth)

    @cached_property
    def scoring(self) -> Scoring:
        return Scoring(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = Sense6Client
