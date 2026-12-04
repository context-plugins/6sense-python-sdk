from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_model import ListModel, ListModelDict


class Segments(SdkBaseModel):
    ids: Optional[list[int]] = UNSET
    names: Optional[list[str]] = UNSET
    list_: Optional[list[ListModel]] = Field(default=UNSET, alias="list")


class SegmentsDict(TypedDict):
    ids: NotRequired[list[int]]
    names: NotRequired[list[str]]
    list_: NotRequired[list[ListModelDict]]
