from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Company6SenseEnrichmentApi(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    domain: Optional[str] = UNSET
    country: Optional[str] = UNSET
    state: Optional[str] = UNSET
    city: Optional[str] = UNSET
    industry: Optional[str] = UNSET
    employees: Optional[int] = UNSET


class Company6SenseEnrichmentApiDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    domain: NotRequired[str]
    country: NotRequired[str]
    state: NotRequired[str]
    city: NotRequired[str]
    industry: NotRequired[str]
    employees: NotRequired[int]
