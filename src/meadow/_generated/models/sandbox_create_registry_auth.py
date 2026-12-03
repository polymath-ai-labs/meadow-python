from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxCreateRegistryAuth")


@_attrs_define
class SandboxCreateRegistryAuth:
    """Login for a private `image`. Both fields are required when it is sent. Needs `image`, and cannot be combined with
    `image_id` or a Meadow image id in `image`. Daytona does not support it and is skipped. To give the login once,
    build the image with `POST /v1/images` and its own `registry_auth`, then start sandboxes from the image id.

        Attributes:
            username (str | Unset): The registry user name.
            password (str | Unset): The registry password or token. Never returned.
    """

    username: str | Unset = UNSET
    password: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        username = self.username

        password = self.password

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if username is not UNSET:
            field_dict["username"] = username
        if password is not UNSET:
            field_dict["password"] = password

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        username = d.pop("username", UNSET)

        password = d.pop("password", UNSET)

        sandbox_create_registry_auth = cls(
            username=username,
            password=password,
        )

        sandbox_create_registry_auth.additional_properties = d
        return sandbox_create_registry_auth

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
