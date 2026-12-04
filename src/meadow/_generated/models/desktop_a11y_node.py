from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.desktop_a11y_bounds import DesktopA11YBounds


T = TypeVar("T", bound="DesktopA11YNode")


@_attrs_define
class DesktopA11YNode:
    """
    Attributes:
        id (str):
        name (str):
        role (str):
        states (list[str]):
        bounds (DesktopA11YBounds):
        actions (list[str] | Unset):
        description (str | Unset):
        value (None | str | Unset):
        value_truncated (bool | Unset):
        children (list[DesktopA11YNode] | Unset):
    """

    id: str
    name: str
    role: str
    states: list[str]
    bounds: DesktopA11YBounds
    actions: list[str] | Unset = UNSET
    description: str | Unset = UNSET
    value: None | str | Unset = _attrs_field(default=UNSET, repr=False)
    value_truncated: bool | Unset = UNSET
    children: list[DesktopA11YNode] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        role = self.role

        states = self.states

        bounds = self.bounds.to_dict()

        actions: list[str] | Unset = UNSET
        if not isinstance(self.actions, Unset):
            actions = self.actions

        description = self.description

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        value_truncated = self.value_truncated

        children: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = []
            for children_item_data in self.children:
                children_item = children_item_data.to_dict()
                children.append(children_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "role": role,
                "states": states,
                "bounds": bounds,
            }
        )
        if actions is not UNSET:
            field_dict["actions"] = actions
        if description is not UNSET:
            field_dict["description"] = description
        if value is not UNSET:
            field_dict["value"] = value
        if value_truncated is not UNSET:
            field_dict["value_truncated"] = value_truncated
        if children is not UNSET:
            field_dict["children"] = children

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.desktop_a11y_bounds import DesktopA11YBounds  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        role = d.pop("role")

        states = cast(list[str], d.pop("states"))

        bounds = DesktopA11YBounds.from_dict(d.pop("bounds"))

        actions = cast(list[str], d.pop("actions", UNSET))

        description = d.pop("description", UNSET)

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        value_truncated = d.pop("value_truncated", UNSET)

        _children = d.pop("children", UNSET)
        children: list[DesktopA11YNode] | Unset = UNSET
        if _children is not UNSET:
            children = []
            for children_item_data in _children:
                children_item = DesktopA11YNode.from_dict(children_item_data)

                children.append(children_item)

        desktop_a11y_node = cls(
            id=id,
            name=name,
            role=role,
            states=states,
            bounds=bounds,
            actions=actions,
            description=description,
            value=value,
            value_truncated=value_truncated,
            children=children,
        )

        desktop_a11y_node.additional_properties = d
        return desktop_a11y_node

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
