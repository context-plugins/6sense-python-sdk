from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndustryV2(SdkBaseModel):
    industry: Optional[str] = UNSET
    subindustry: Optional[str] = UNSET


class IndustryV2Dict(TypedDict):
    industry: NotRequired[str]
    subindustry: NotRequired[str]
