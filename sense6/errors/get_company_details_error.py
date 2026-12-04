from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCompanyDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCompanyDetailsError:
    def map(self, status_code: int, content: bytes) -> GetCompanyDetailsErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_company_details_error_mapper: Final[ErrorMapper[GetCompanyDetailsErrorBody]] = _GetCompanyDetailsError()
