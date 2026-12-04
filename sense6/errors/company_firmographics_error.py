from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

CompanyFirmographicsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _CompanyFirmographicsError:
    def map(self, status_code: int, content: bytes) -> CompanyFirmographicsErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


company_firmographics_error_mapper: Final[ErrorMapper[CompanyFirmographicsErrorBody]] = _CompanyFirmographicsError()
