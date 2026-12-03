from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.modal_environment_role import ModalEnvironmentRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="ModalEnvironment")


@_attrs_define
class ModalEnvironment:
    """
    Attributes:
        name (str): The environment name, as a `modal` key's `environment` takes it.
        default (bool): True for the workspace's default environment.
        role (ModalEnvironmentRole | Unset): The token's role in the environment, as Modal reports it. Left out when
            Modal sends none. Creating sandboxes needs `contributor`.
    """

    name: str
    default: bool
    role: ModalEnvironmentRole | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        default = self.default

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "default": default,
            }
        )
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        default = d.pop("default")

        _role = d.pop("role", UNSET)
        role: ModalEnvironmentRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = ModalEnvironmentRole(_role)

        modal_environment = cls(
            name=name,
            default=default,
            role=role,
        )

        modal_environment.additional_properties = d
        return modal_environment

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
