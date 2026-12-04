from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.buying_stage import BuyingStageOrStr
from .enums.profile_fit import ProfileFitOrStr


class ProductScore(SdkBaseModel):
    product: Optional[str] = UNSET
    product_display_name: Optional[str] = UNSET
    is_6qa: Optional[bool] = UNSET
    intent_score: Optional[int] = UNSET
    buying_stage: Optional[BuyingStageOrStr] = UNSET
    profile_score: Optional[int] = UNSET
    profile_fit: Optional[ProfileFitOrStr] = UNSET


class ProductScoreDict(TypedDict):
    product: NotRequired[str]
    product_display_name: NotRequired[str]
    is_6qa: NotRequired[bool]
    intent_score: NotRequired[int]
    buying_stage: NotRequired[BuyingStageOrStr]
    profile_score: NotRequired[int]
    profile_fit: NotRequired[ProfileFitOrStr]
