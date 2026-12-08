from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_actions_result_content_type import DesktopActionsResultContentType
from ..models.desktop_actions_result_object import DesktopActionsResultObject

T = TypeVar("T", bound="DesktopActionsResult")


@_attrs_define
class DesktopActionsResult:
    """
    Attributes:
        object_ (DesktopActionsResultObject):
        actions_sent (int): How many inputs Meadow sent: all of them.
        screenshot_base64 (None | str): The picture, base64 encoded. Null without `screenshot_after`.
        content_type (DesktopActionsResultContentType | None): The picture's type. Null without `screenshot_after`.
        width (int | None): The picture's width in pixels. Null without `screenshot_after`.
        height (int | None): The picture's height in pixels. Null without `screenshot_after`.
    """

    object_: DesktopActionsResultObject
    actions_sent: int
    screenshot_base64: None | str = _attrs_field(repr=False)
    content_type: DesktopActionsResultContentType | None
    width: int | None
    height: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        actions_sent = self.actions_sent

        screenshot_base64: None | str
        screenshot_base64 = self.screenshot_base64

        content_type: None | str
        if isinstance(self.content_type, DesktopActionsResultContentType):
            content_type = self.content_type.value
        else:
            content_type = self.content_type

        width: int | None
        width = self.width

        height: int | None
        height = self.height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "actions_sent": actions_sent,
                "screenshot_base64": screenshot_base64,
                "content_type": content_type,
                "width": width,
                "height": height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = DesktopActionsResultObject(d.pop("object"))

        actions_sent = d.pop("actions_sent")

        def _parse_screenshot_base64(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        screenshot_base64 = _parse_screenshot_base64(d.pop("screenshot_base64"))

        def _parse_content_type(data: object) -> DesktopActionsResultContentType | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                content_type_type_1 = DesktopActionsResultContentType(data)

                return content_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DesktopActionsResultContentType | None, data)

        content_type = _parse_content_type(d.pop("content_type"))

        def _parse_width(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        width = _parse_width(d.pop("width"))

        def _parse_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        height = _parse_height(d.pop("height"))

        desktop_actions_result = cls(
            object_=object_,
            actions_sent=actions_sent,
            screenshot_base64=screenshot_base64,
            content_type=content_type,
            width=width,
            height=height,
        )

        desktop_actions_result.additional_properties = d
        return desktop_actions_result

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
