from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SelfServeWorkspaceCreate")


@_attrs_define
class SelfServeWorkspaceCreate:
    """
    Attributes:
        name (str | Unset): Optional name for the new personal account. Defaults to `Personal` when omitted.
    """

    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        self_serve_workspace_create = cls(
            name=name,
        )

        return self_serve_workspace_create
