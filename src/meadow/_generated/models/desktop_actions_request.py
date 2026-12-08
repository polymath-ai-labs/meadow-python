from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_actions_request_format import DesktopActionsRequestFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.desktop_input import DesktopInput


T = TypeVar("T", bound="DesktopActionsRequest")


@_attrs_define
class DesktopActionsRequest:
    """The body of `POST /v1/machines/{machine_id}/desktop/actions`. Unknown fields return 400.

    Attributes:
        actions (list[DesktopInput]): The inputs to send, in order.
        wait_ms (int | Unset): Milliseconds to wait after each input. Default: 0.
        screenshot_after (bool | Unset): Return a picture of the screen after the last input. Default: False.
        format_ (DesktopActionsRequestFormat | Unset): Picture format (requires `screenshot_after` and the `desktop-
            extras` flag).
        quality (int | Unset): JPEG quality from 1 to 100 (requires `screenshot_after` and the `desktop-extras` flag).
        scale (float | Unset): Downscale factor from 0.1 to 1.0 (requires `screenshot_after` and the `desktop-extras`
            flag).
    """

    actions: list[DesktopInput]
    wait_ms: int | Unset = 0
    screenshot_after: bool | Unset = False
    format_: DesktopActionsRequestFormat | Unset = UNSET
    quality: int | Unset = UNSET
    scale: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        actions = []
        for actions_item_data in self.actions:
            actions_item = actions_item_data.to_dict()
            actions.append(actions_item)

        wait_ms = self.wait_ms

        screenshot_after = self.screenshot_after

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_.value

        quality = self.quality

        scale = self.scale

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "actions": actions,
            }
        )
        if wait_ms is not UNSET:
            field_dict["wait_ms"] = wait_ms
        if screenshot_after is not UNSET:
            field_dict["screenshot_after"] = screenshot_after
        if format_ is not UNSET:
            field_dict["format"] = format_
        if quality is not UNSET:
            field_dict["quality"] = quality
        if scale is not UNSET:
            field_dict["scale"] = scale

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.desktop_input import DesktopInput  # noqa: PLC0415

        d = dict(src_dict)
        actions = []
        _actions = d.pop("actions")
        for actions_item_data in _actions:
            actions_item = DesktopInput.from_dict(actions_item_data)

            actions.append(actions_item)

        wait_ms = d.pop("wait_ms", UNSET)

        screenshot_after = d.pop("screenshot_after", UNSET)

        _format_ = d.pop("format", UNSET)
        format_: DesktopActionsRequestFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = DesktopActionsRequestFormat(_format_)

        quality = d.pop("quality", UNSET)

        scale = d.pop("scale", UNSET)

        desktop_actions_request = cls(
            actions=actions,
            wait_ms=wait_ms,
            screenshot_after=screenshot_after,
            format_=format_,
            quality=quality,
            scale=scale,
        )

        desktop_actions_request.additional_properties = d
        return desktop_actions_request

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
