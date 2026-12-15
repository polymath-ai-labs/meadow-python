from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineConnectionNativeSSH")


@_attrs_define
class MachineConnectionNativeSSH:
    """
    Attributes:
        host (str):
        port (int):
        username (str):
        private_key (str | Unset): Ephemeral SSH private key when the provider uses key authentication.
        expires_at (datetime.datetime | Unset):
    """

    host: str
    port: int
    username: str = _attrs_field(repr=False)
    private_key: str | Unset = _attrs_field(default=UNSET, repr=False)
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        port = self.port

        username = self.username

        private_key = self.private_key

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "port": port,
                "username": username,
            }
        )
        if private_key is not UNSET:
            field_dict["private_key"] = private_key
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        host = d.pop("host")

        port = d.pop("port")

        username = d.pop("username")

        private_key = d.pop("private_key", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        machine_connection_native_ssh = cls(
            host=host,
            port=port,
            username=username,
            private_key=private_key,
            expires_at=expires_at,
        )

        machine_connection_native_ssh.additional_properties = d
        return machine_connection_native_ssh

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
