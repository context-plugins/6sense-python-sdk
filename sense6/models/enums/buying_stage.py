from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BuyingStage(str, Enum):
    PURCHASE = "Purchase"
    DECISION = "Decision"
    CONSIDERATION = "Consideration"
    AWARENESS = "Awareness"
    TARGET = "Target"

    __str__ = str.__str__


BuyingStageOrStr: TypeAlias = Annotated[BuyingStage | str, open_enum_validator(BuyingStage)]
