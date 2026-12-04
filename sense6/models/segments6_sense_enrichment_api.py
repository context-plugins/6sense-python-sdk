from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Segments6SenseEnrichmentApi(SdkBaseModel):
    ids: Optional[list[int]] = UNSET
    names: Optional[list[str]] = UNSET
    list_: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="list")


class Segments6SenseEnrichmentApiDict(TypedDict):
    ids: NotRequired[list[int]]
    names: NotRequired[list[str]]
    list_: NotRequired[list[dict[str, Any]]]
