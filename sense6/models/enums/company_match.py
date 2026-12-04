from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompanyMatch(str, Enum):
    MATCH = "Match"
    NON_ACTIONABLE_MATCH = "Non-actionable Match"
    NO_MATCH = "No Match"

    __str__ = str.__str__


CompanyMatchOrStr: TypeAlias = Annotated[CompanyMatch | str, open_enum_validator(CompanyMatch)]
