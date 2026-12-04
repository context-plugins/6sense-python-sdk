from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnrichmentRequest(SdkBaseModel):
    """At least one of email, linkedInUrl, or peopleId is required."""

    email: Optional[str] = UNSET
    linked_in_url: Optional[str] = Field(default=UNSET, alias="linkedInUrl")
    people_id: Optional[str] = Field(default=UNSET, alias="peopleId")
    reference_keys: Optional[dict[str, str]] = Field(default=UNSET, alias="referenceKeys")


class EnrichmentRequestDict(TypedDict):
    email: NotRequired[str]
    linked_in_url: NotRequired[str]
    people_id: NotRequired[str]
    reference_keys: NotRequired[dict[str, str]]
