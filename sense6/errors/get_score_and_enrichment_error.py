from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetScoreAndEnrichmentErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetScoreAndEnrichmentError:
    def map(self, status_code: int, content: bytes) -> GetScoreAndEnrichmentErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_score_and_enrichment_error_mapper: Final[
    ErrorMapper[GetScoreAndEnrichmentErrorBody]
] = _GetScoreAndEnrichmentError()
