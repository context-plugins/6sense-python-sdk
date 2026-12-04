from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Account(SdkBaseModel):
    name: Optional[str] = UNSET
    domain: Optional[str] = UNSET
    country: Optional[str] = UNSET


class AccountDict(TypedDict):
    name: NotRequired[str]
    domain: NotRequired[str]
    country: NotRequired[str]
