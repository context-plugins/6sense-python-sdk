from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enriched_contact import EnrichedContact, EnrichedContactDict


class EnrichmentResponse(SdkBaseModel):
    contacts: Optional[list[EnrichedContact]] = UNSET


class EnrichmentResponseDict(TypedDict):
    contacts: NotRequired[list[EnrichedContactDict]]
