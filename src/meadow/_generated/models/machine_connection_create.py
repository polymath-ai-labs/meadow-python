from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.machine_connection_purpose import MachineConnectionPurpose
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineConnectionCreate")


@_attrs_define
class MachineConnectionCreate:
    """
    Attributes:
        purpose (MachineConnectionPurpose | Unset): Intended client protocol carried over the connection.
        client_public_key (str | Unset): Optional SSH public key presented by the local client.
        ttl_seconds (int | Unset): Requested session lifetime in seconds (60 to 3600, default 3600).
        prefer_relay (bool | Unset): Force Tier 2 binary WebSocket relay even when native SSH is available.
    """

    purpose: MachineConnectionPurpose | Unset = UNSET
    client_public_key: str | Unset = UNSET
    ttl_seconds: int | Unset = UNSET
    prefer_relay: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        purpose: str | Unset = UNSET
        if not isinstance(self.purpose, Unset):
            purpose = self.purpose.value

        client_public_key = self.client_public_key

        ttl_seconds = self.ttl_seconds

        prefer_relay = self.prefer_relay

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if client_public_key is not UNSET:
            field_dict["client_public_key"] = client_public_key
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds
        if prefer_relay is not UNSET:
            field_dict["prefer_relay"] = prefer_relay

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _purpose = d.pop("purpose", UNSET)
        purpose: MachineConnectionPurpose | Unset
        if isinstance(_purpose, Unset):
            purpose = UNSET
        else:
            purpose = MachineConnectionPurpose(_purpose)

        client_public_key = d.pop("client_public_key", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        prefer_relay = d.pop("prefer_relay", UNSET)

        machine_connection_create = cls(
            purpose=purpose,
            client_public_key=client_public_key,
            ttl_seconds=ttl_seconds,
            prefer_relay=prefer_relay,
        )

        return machine_connection_create
