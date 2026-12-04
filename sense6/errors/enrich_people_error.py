from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnrichPeopleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnrichPeopleError:
    def map(self, status_code: int, content: bytes) -> EnrichPeopleErrorBody:
        match status_code:
            case 401 | 422 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enrich_people_error_mapper: Final[ErrorMapper[EnrichPeopleErrorBody]] = _EnrichPeopleError()
