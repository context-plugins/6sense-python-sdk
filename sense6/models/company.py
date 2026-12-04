from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.company_match import CompanyMatchOrStr
from .industry_v2 import IndustryV2, IndustryV2Dict


class Company(SdkBaseModel):
    company_match: Optional[CompanyMatchOrStr] = UNSET
    additional_comment: Optional[str] = UNSET
    company_id: Optional[str] = Field(default=UNSET, alias="companyId")
    domain: Optional[str] = UNSET
    name: Optional[str] = UNSET
    region: Optional[str] = UNSET
    country: Optional[str] = UNSET
    country_iso_code: Optional[str] = UNSET
    state: Optional[str] = UNSET
    state_code: Optional[str] = UNSET
    city: Optional[str] = UNSET
    address: Optional[str] = UNSET
    zip: Optional[str] = UNSET
    phone: Optional[str] = UNSET
    industry: Optional[str] = UNSET
    industry_v2: Optional[list[IndustryV2]] = UNSET
    employee_range: Optional[str] = UNSET
    employee_count: Optional[int] = UNSET
    revenue_range: Optional[str] = UNSET
    annual_revenue: Optional[float] = UNSET
    is_blacklisted: Optional[bool] = UNSET
    is_6qa: Optional[bool] = UNSET
    geo_ip_country: Optional[str] = Field(default=UNSET, alias="geoIP_country")
    geo_ip_state: Optional[str] = Field(default=UNSET, alias="geoIP_state")
    geo_ip_city: Optional[str] = Field(default=UNSET, alias="geoIP_city")
    sic: Optional[str] = UNSET
    sic_description: Optional[str] = UNSET
    naics: Optional[str] = UNSET
    naics_description: Optional[str] = UNSET


class CompanyDict(TypedDict):
    company_match: NotRequired[CompanyMatchOrStr]
    additional_comment: NotRequired[str]
    company_id: NotRequired[str]
    domain: NotRequired[str]
    name: NotRequired[str]
    region: NotRequired[str]
    country: NotRequired[str]
    country_iso_code: NotRequired[str]
    state: NotRequired[str]
    state_code: NotRequired[str]
    city: NotRequired[str]
    address: NotRequired[str]
    zip: NotRequired[str]
    phone: NotRequired[str]
    industry: NotRequired[str]
    industry_v2: NotRequired[list[IndustryV2Dict]]
    employee_range: NotRequired[str]
    employee_count: NotRequired[int]
    revenue_range: NotRequired[str]
    annual_revenue: NotRequired[float]
    is_blacklisted: NotRequired[bool]
    is_6qa: NotRequired[bool]
    geo_ip_country: NotRequired[str]
    geo_ip_state: NotRequired[str]
    geo_ip_city: NotRequired[str]
    sic: NotRequired[str]
    sic_description: NotRequired[str]
    naics: NotRequired[str]
    naics_description: NotRequired[str]
