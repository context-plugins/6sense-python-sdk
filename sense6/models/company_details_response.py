from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .company import Company, CompanyDict
from .enums.confidence import ConfidenceOrStr
from .product_score import ProductScore, ProductScoreDict
from .segments import Segments, SegmentsDict


class CompanyDetailsResponse(SdkBaseModel):
    company: Optional[Company] = UNSET
    scores: Optional[list[ProductScore]] = UNSET
    segments: Optional[Segments] = UNSET
    confidence: Optional[ConfidenceOrStr] = UNSET


class CompanyDetailsResponseDict(TypedDict):
    company: NotRequired[CompanyDict]
    scores: NotRequired[list[ProductScoreDict]]
    segments: NotRequired[SegmentsDict]
    confidence: NotRequired[ConfidenceOrStr]
