from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .company6_sense_enrichment_api import Company6SenseEnrichmentApi, Company6SenseEnrichmentApiDict
from .education import Education, EducationDict
from .enums.email_confidence import EmailConfidenceOrStr


class EnrichedContact(SdkBaseModel):
    id: Optional[str] = UNSET
    email: Optional[str] = UNSET
    email_confidence: Optional[EmailConfidenceOrStr] = Field(default=UNSET, alias="emailConfidence")
    full_name: Optional[str] = Field(default=UNSET, alias="fullName")
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    job_function: Optional[str] = Field(default=UNSET, alias="jobFunction")
    job_level: Optional[str] = Field(default=UNSET, alias="jobLevel")
    job_seniority: Optional[str] = Field(default=UNSET, alias="jobSeniority")
    phone: Optional[str] = UNSET
    mobile_phone: Optional[str] = Field(default=UNSET, alias="mobilePhone")
    linkedin_url: Optional[str] = Field(default=UNSET, alias="linkedinUrl")
    linkedin_id: Optional[str] = Field(default=UNSET, alias="linkedinId")
    twitter_handle: Optional[str] = Field(default=UNSET, alias="twitterHandle")
    location: Optional[str] = UNSET
    skills: Optional[list[str]] = UNSET
    education: Optional[list[Education]] = UNSET
    company: Optional[Company6SenseEnrichmentApi] = UNSET
    reference_keys: Optional[dict[str, str]] = Field(default=UNSET, alias="referenceKeys")


class EnrichedContactDict(TypedDict):
    id: NotRequired[str]
    email: NotRequired[str]
    email_confidence: NotRequired[EmailConfidenceOrStr]
    full_name: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    job_title: NotRequired[str]
    job_function: NotRequired[str]
    job_level: NotRequired[str]
    job_seniority: NotRequired[str]
    phone: NotRequired[str]
    mobile_phone: NotRequired[str]
    linkedin_url: NotRequired[str]
    linkedin_id: NotRequired[str]
    twitter_handle: NotRequired[str]
    location: NotRequired[str]
    skills: NotRequired[list[str]]
    education: NotRequired[list[EducationDict]]
    company: NotRequired[Company6SenseEnrichmentApiDict]
    reference_keys: NotRequired[dict[str, str]]
