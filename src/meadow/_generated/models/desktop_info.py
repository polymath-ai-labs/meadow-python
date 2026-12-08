from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.desktop_cursor import DesktopCursor
    from ..models.desktop_display import DesktopDisplay


T = TypeVar("T", bound="DesktopInfo")


@_attrs_define
class DesktopInfo:
    """
    Attributes:
        displays (list[DesktopDisplay]):
        cursor (DesktopCursor | Unset):
    """

    displays: list[DesktopDisplay]
    cursor: DesktopCursor | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        displays = []
        for displays_item_data in self.displays:
            displays_item = displays_item_data.to_dict()
            displays.append(displays_item)

        cursor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cursor, Unset):
            cursor = self.cursor.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "displays": displays,
            }
        )
        if cursor is not UNSET:
            field_dict["cursor"] = cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.desktop_cursor import DesktopCursor  # noqa: PLC0415
        from ..models.desktop_display import DesktopDisplay  # noqa: PLC0415

        d = dict(src_dict)
        displays = []
        _displays = d.pop("displays")
        for displays_item_data in _displays:
            displays_item = DesktopDisplay.from_dict(displays_item_data)

            displays.append(displays_item)

        _cursor = d.pop("cursor", UNSET)
        cursor: DesktopCursor | Unset
        if isinstance(_cursor, Unset):
            cursor = UNSET
        else:
            cursor = DesktopCursor.from_dict(_cursor)

        desktop_info = cls(
            displays=displays,
            cursor=cursor,
        )

        desktop_info.additional_properties = d
        return desktop_info

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
