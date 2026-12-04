from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PeopleSearchRequest(SdkBaseModel):
    domain: str
    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    job_function: Optional[str] = Field(default=UNSET, alias="jobFunction")
    job_level: Optional[str] = Field(default=UNSET, alias="jobLevel")
    location: Optional[str] = UNSET
    industry: Optional[str] = UNSET
    limit: Optional[int] = UNSET


class PeopleSearchRequestDict(TypedDict):
    domain: str
    job_title: NotRequired[str]
    job_function: NotRequired[str]
    job_level: NotRequired[str]
    location: NotRequired[str]
    industry: NotRequired[str]
    limit: NotRequired[int]
