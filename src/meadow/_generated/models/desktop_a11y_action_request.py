from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_a11y_action_request_type import DesktopA11YActionRequestType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DesktopA11YActionRequest")


@_attrs_define
class DesktopA11YActionRequest:
    """
    Attributes:
        id (str):
        type_ (DesktopA11YActionRequestType):
        action (str | Unset):
        value (str | Unset):
    """

    id: str
    type_: DesktopA11YActionRequestType
    action: str | Unset = UNSET
    value: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        action = self.action

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
            }
        )
        if action is not UNSET:
            field_dict["action"] = action
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = DesktopA11YActionRequestType(d.pop("type"))

        action = d.pop("action", UNSET)

        value = d.pop("value", UNSET)

        desktop_a11y_action_request = cls(
            id=id,
            type_=type_,
            action=action,
            value=value,
        )

        desktop_a11y_action_request.additional_properties = d
        return desktop_a11y_action_request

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
