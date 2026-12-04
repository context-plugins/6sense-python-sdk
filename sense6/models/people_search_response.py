from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .person_summary import PersonSummary, PersonSummaryDict


class PeopleSearchResponse(SdkBaseModel):
    people: Optional[list[PersonSummary]] = UNSET
    total_results: Optional[int] = Field(default=UNSET, alias="totalResults")


class PeopleSearchResponseDict(TypedDict):
    people: NotRequired[list[PersonSummaryDict]]
    total_results: NotRequired[int]
