from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account import Account, AccountDict


class SegmentAccountsResponse(SdkBaseModel):
    count: Optional[int] = UNSET
    created_at: Optional[str] = UNSET
    accounts: Optional[list[Account]] = UNSET


class SegmentAccountsResponseDict(TypedDict):
    count: NotRequired[int]
    created_at: NotRequired[str]
    accounts: NotRequired[list[AccountDict]]
