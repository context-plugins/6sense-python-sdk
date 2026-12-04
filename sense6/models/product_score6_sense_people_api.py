from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProductScore6SensePeopleApi(SdkBaseModel):
    product: Optional[str] = UNSET
    company_intent_score: Optional[int] = UNSET
    company_buying_stage: Optional[str] = UNSET
    company_profile_score: Optional[int] = UNSET
    company_profile_fit: Optional[str] = UNSET
    contact_intent_score: Optional[int] = UNSET
    contact_grade: Optional[str] = UNSET
    contact_profile_score: Optional[int] = UNSET
    contact_profile_fit: Optional[str] = UNSET


class ProductScore6SensePeopleApiDict(TypedDict):
    product: NotRequired[str]
    company_intent_score: NotRequired[int]
    company_buying_stage: NotRequired[str]
    company_profile_score: NotRequired[int]
    company_profile_fit: NotRequired[str]
    contact_intent_score: NotRequired[int]
    contact_grade: NotRequired[str]
    contact_profile_score: NotRequired[int]
    contact_profile_fit: NotRequired[str]
