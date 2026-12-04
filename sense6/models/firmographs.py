from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Firmographs(SdkBaseModel):
    domain: Optional[str] = UNSET
    name: Optional[str] = UNSET
    region: Optional[str] = UNSET
    country: Optional[str] = UNSET
    country_iso_code: Optional[str] = Field(default=UNSET, alias="countryISOCode")
    state: Optional[str] = UNSET
    city: Optional[str] = UNSET
    street_address: Optional[str] = Field(default=UNSET, alias="streetAddress")
    postal_code: Optional[str] = Field(default=UNSET, alias="postalCode")
    company_phone: Optional[str] = Field(default=UNSET, alias="companyPhone")
    industry: Optional[str] = UNSET
    employee_range: Optional[str] = Field(default=UNSET, alias="employeeRange")
    revenue_range: Optional[str] = Field(default=UNSET, alias="revenueRange")
    employee_count: Optional[str] = Field(default=UNSET, alias="employeeCount")
    annual_revenue: Optional[str] = Field(default=UNSET, alias="annualRevenue")
    segments: Optional[list[str]] = UNSET
    industry_v2_ranked_list: Optional[list[str]] = Field(default=UNSET, alias="industryV2RankedList")
    siccode: Optional[str] = UNSET
    naicscode: Optional[str] = UNSET
    sicdescription: Optional[str] = UNSET
    naicsdescription: Optional[str] = UNSET
    naciscode: Optional[str] = UNSET
    industry_v2: Optional[list[str]] = UNSET


class FirmographsDict(TypedDict):
    domain: NotRequired[str]
    name: NotRequired[str]
    region: NotRequired[str]
    country: NotRequired[str]
    country_iso_code: NotRequired[str]
    state: NotRequired[str]
    city: NotRequired[str]
    street_address: NotRequired[str]
    postal_code: NotRequired[str]
    company_phone: NotRequired[str]
    industry: NotRequired[str]
    employee_range: NotRequired[str]
    revenue_range: NotRequired[str]
    employee_count: NotRequired[str]
    annual_revenue: NotRequired[str]
    segments: NotRequired[list[str]]
    industry_v2_ranked_list: NotRequired[list[str]]
    siccode: NotRequired[str]
    naicscode: NotRequired[str]
    sicdescription: NotRequired[str]
    naicsdescription: NotRequired[str]
    naciscode: NotRequired[str]
    industry_v2: NotRequired[list[str]]
