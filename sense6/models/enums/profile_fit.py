from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProfileFit(str, Enum):
    STRONG = "Strong"
    MODERATE = "Moderate"
    WEAK = "Weak"

    __str__ = str.__str__


ProfileFitOrStr: TypeAlias = Annotated[ProfileFit | str, open_enum_validator(ProfileFit)]
