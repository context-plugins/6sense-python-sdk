from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PersonSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    full_name: Optional[str] = Field(default=UNSET, alias="fullName")
    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    job_function: Optional[str] = Field(default=UNSET, alias="jobFunction")
    job_level: Optional[str] = Field(default=UNSET, alias="jobLevel")
    location: Optional[str] = UNSET
    linkedin_url: Optional[str] = Field(default=UNSET, alias="linkedinUrl")
    has_email: Optional[bool] = Field(default=UNSET, alias="hasEmail")
    has_phone: Optional[bool] = Field(default=UNSET, alias="hasPhone")
    has_mobile_phone: Optional[bool] = Field(default=UNSET, alias="hasMobilePhone")


class PersonSummaryDict(TypedDict):
    id: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    full_name: NotRequired[str]
    job_title: NotRequired[str]
    job_function: NotRequired[str]
    job_level: NotRequired[str]
    location: NotRequired[str]
    linkedin_url: NotRequired[str]
    has_email: NotRequired[bool]
    has_phone: NotRequired[bool]
    has_mobile_phone: NotRequired[bool]
