from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_score6_sense_people_api import ProductScore6SensePeopleApi, ProductScore6SensePeopleApiDict


class ScribeScoreResponse(SdkBaseModel):
    scores: Optional[list[ProductScore6SensePeopleApi]] = UNSET


class ScribeScoreResponseDict(TypedDict):
    scores: NotRequired[list[ProductScore6SensePeopleApiDict]]
