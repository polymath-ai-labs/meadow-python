from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DesktopDisplay")


@_attrs_define
class DesktopDisplay:
    """
    Attributes:
        id (int):
        x (int):
        y (int):
        width (int):
        height (int):
        is_active (bool):
    """

    id: int
    x: int
    y: int
    width: int
    height: int
    is_active: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        x = self.x

        y = self.y

        width = self.width

        height = self.height

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "x": x,
                "y": y,
                "width": width,
                "height": height,
                "is_active": is_active,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        x = d.pop("x")

        y = d.pop("y")

        width = d.pop("width")

        height = d.pop("height")

        is_active = d.pop("is_active")

        desktop_display = cls(
            id=id,
            x=x,
            y=y,
            width=width,
            height=height,
            is_active=is_active,
        )

        desktop_display.additional_properties = d
        return desktop_display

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
