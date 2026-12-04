from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firmographs import Firmographs, FirmographsDict
from .product_score6_sense_people_api import ProductScore6SensePeopleApi, ProductScore6SensePeopleApiDict
from .segments6_sense_enrichment_api import Segments6SenseEnrichmentApi, Segments6SenseEnrichmentApiDict


class ScribeResponse(SdkBaseModel):
    company: Optional[Firmographs] = UNSET
    scores: Optional[list[ProductScore6SensePeopleApi]] = UNSET
    segments: Optional[Segments6SenseEnrichmentApi] = UNSET


class ScribeResponseDict(TypedDict):
    company: NotRequired[FirmographsDict]
    scores: NotRequired[list[ProductScore6SensePeopleApiDict]]
    segments: NotRequired[Segments6SenseEnrichmentApiDict]
