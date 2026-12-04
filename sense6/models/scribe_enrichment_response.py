from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .firmographs import Firmographs, FirmographsDict
from .segments6_sense_enrichment_api import Segments6SenseEnrichmentApi, Segments6SenseEnrichmentApiDict


class ScribeEnrichmentResponse(SdkBaseModel):
    company: Optional[Firmographs] = UNSET
    segments: Optional[Segments6SenseEnrichmentApi] = UNSET


class ScribeEnrichmentResponseDict(TypedDict):
    company: NotRequired[FirmographsDict]
    segments: NotRequired[Segments6SenseEnrichmentApiDict]
