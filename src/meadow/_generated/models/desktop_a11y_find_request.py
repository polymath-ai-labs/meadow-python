from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_a11y_find_request_name_match import DesktopA11YFindRequestNameMatch
from ..models.desktop_a11y_find_request_scope import DesktopA11YFindRequestScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="DesktopA11YFindRequest")


@_attrs_define
class DesktopA11YFindRequest:
    """
    Attributes:
        scope (DesktopA11YFindRequestScope | Unset):
        pid (int | Unset):
        role (str | Unset):
        name (str | Unset):
        name_match (DesktopA11YFindRequestNameMatch | Unset):
        states (list[str] | Unset):
        limit (int | Unset):
    """

    scope: DesktopA11YFindRequestScope | Unset = UNSET
    pid: int | Unset = UNSET
    role: str | Unset = UNSET
    name: str | Unset = UNSET
    name_match: DesktopA11YFindRequestNameMatch | Unset = UNSET
    states: list[str] | Unset = UNSET
    limit: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        pid = self.pid

        role = self.role

        name = self.name

        name_match: str | Unset = UNSET
        if not isinstance(self.name_match, Unset):
            name_match = self.name_match.value

        states: list[str] | Unset = UNSET
        if not isinstance(self.states, Unset):
            states = self.states

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scope is not UNSET:
            field_dict["scope"] = scope
        if pid is not UNSET:
            field_dict["pid"] = pid
        if role is not UNSET:
            field_dict["role"] = role
        if name is not UNSET:
            field_dict["name"] = name
        if name_match is not UNSET:
            field_dict["name_match"] = name_match
        if states is not UNSET:
            field_dict["states"] = states
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _scope = d.pop("scope", UNSET)
        scope: DesktopA11YFindRequestScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = DesktopA11YFindRequestScope(_scope)

        pid = d.pop("pid", UNSET)

        role = d.pop("role", UNSET)

        name = d.pop("name", UNSET)

        _name_match = d.pop("name_match", UNSET)
        name_match: DesktopA11YFindRequestNameMatch | Unset
        if isinstance(_name_match, Unset):
            name_match = UNSET
        else:
            name_match = DesktopA11YFindRequestNameMatch(_name_match)

        states = cast(list[str], d.pop("states", UNSET))

        limit = d.pop("limit", UNSET)

        desktop_a11y_find_request = cls(
            scope=scope,
            pid=pid,
            role=role,
            name=name,
            name_match=name_match,
            states=states,
            limit=limit,
        )

        desktop_a11y_find_request.additional_properties = d
        return desktop_a11y_find_request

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
