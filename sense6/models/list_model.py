from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListModel(SdkBaseModel):
    id: Optional[int] = UNSET
    name: Optional[str] = UNSET


class ListModelDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
