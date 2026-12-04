from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Education(SdkBaseModel):
    school_name: Optional[str] = Field(default=UNSET, alias="schoolName")
    degrees: Optional[list[str]] = UNSET
    start_date: Optional[str] = Field(default=UNSET, alias="startDate")
    end_date: Optional[str] = Field(default=UNSET, alias="endDate")
    school_website: Optional[str] = Field(default=UNSET, alias="schoolWebsite")
    school_location: Optional[str] = Field(default=UNSET, alias="schoolLocation")


class EducationDict(TypedDict):
    school_name: NotRequired[str]
    degrees: NotRequired[list[str]]
    start_date: NotRequired[str]
    end_date: NotRequired[str]
    school_website: NotRequired[str]
    school_location: NotRequired[str]
