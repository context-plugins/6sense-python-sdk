from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmailConfidence(str, Enum):
    A = "A+"
    A2 = "A"
    B = "B"
    C = "C"

    __str__ = str.__str__


EmailConfidenceOrStr: TypeAlias = Annotated[EmailConfidence | str, open_enum_validator(EmailConfidence)]
