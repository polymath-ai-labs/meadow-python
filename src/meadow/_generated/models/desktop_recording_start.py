from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DesktopRecordingStart")


@_attrs_define
class DesktopRecordingStart:
    """
    Attributes:
        label (str | Unset): A name the provider puts in the file name. At most 64 letters, digits, `-`, `_` and `.`.
    """

    label: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label", UNSET)

        desktop_recording_start = cls(
            label=label,
        )

        return desktop_recording_start
