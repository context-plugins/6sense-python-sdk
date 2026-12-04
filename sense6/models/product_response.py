from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProductResponse(SdkBaseModel):
    org: Optional[str] = UNSET
    products: Optional[list[str]] = UNSET


class ProductResponseDict(TypedDict):
    org: NotRequired[str]
    products: NotRequired[list[str]]
