from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_6sense_enrichment_api(self, path: str) -> UrlTemplate:
        return self.config.default_6sense_enrichment_api.resolve(path)

    def default_scribe_scoring_api(self, path: str) -> UrlTemplate:
        return self.config.default_scribe_scoring_api.resolve(path)
