from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_connection_object import MachineConnectionObject
from ..models.machine_connection_purpose import MachineConnectionPurpose
from ..models.machine_connection_transport import MachineConnectionTransport
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_connection_native_ssh import MachineConnectionNativeSSH
    from ..models.machine_connection_relay import MachineConnectionRelay


T = TypeVar("T", bound="MachineConnection")


@_attrs_define
class MachineConnection:
    """
    Attributes:
        object_ (MachineConnectionObject):
        id (str):  Example: conn_0000a1b2.
        machine_id (str):  Example: mch_0000a1b2.
        provider (str):
        purpose (MachineConnectionPurpose): Intended client protocol carried over the connection.
        transport (MachineConnectionTransport): Selected transport for the machine connection.
        status (str): Connection state (pending, open, or closed). Example: pending.
        created_at (datetime.datetime):
        grant_expires_at (datetime.datetime):
        expires_at (datetime.datetime):
        host_key (str | Unset): Pinned SSH host public key for strict verification.
        host_key_fingerprint (str | Unset): Pinned SSH host key SHA-256 fingerprint when the provider returns a
            fingerprint only.
        native_ssh (MachineConnectionNativeSSH | Unset):
        relay (MachineConnectionRelay | Unset):
    """

    object_: MachineConnectionObject
    id: str
    machine_id: str
    provider: str
    purpose: MachineConnectionPurpose
    transport: MachineConnectionTransport
    status: str
    created_at: datetime.datetime
    grant_expires_at: datetime.datetime
    expires_at: datetime.datetime
    host_key: str | Unset = UNSET
    host_key_fingerprint: str | Unset = UNSET
    native_ssh: MachineConnectionNativeSSH | Unset = UNSET
    relay: MachineConnectionRelay | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        machine_id = self.machine_id

        provider = self.provider

        purpose = self.purpose.value

        transport = self.transport.value

        status = self.status

        created_at = self.created_at.isoformat()

        grant_expires_at = self.grant_expires_at.isoformat()

        expires_at = self.expires_at.isoformat()

        host_key = self.host_key

        host_key_fingerprint = self.host_key_fingerprint

        native_ssh: dict[str, Any] | Unset = UNSET
        if not isinstance(self.native_ssh, Unset):
            native_ssh = self.native_ssh.to_dict()

        relay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relay, Unset):
            relay = self.relay.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "machine_id": machine_id,
                "provider": provider,
                "purpose": purpose,
                "transport": transport,
                "status": status,
                "created_at": created_at,
                "grant_expires_at": grant_expires_at,
                "expires_at": expires_at,
            }
        )
        if host_key is not UNSET:
            field_dict["host_key"] = host_key
        if host_key_fingerprint is not UNSET:
            field_dict["host_key_fingerprint"] = host_key_fingerprint
        if native_ssh is not UNSET:
            field_dict["native_ssh"] = native_ssh
        if relay is not UNSET:
            field_dict["relay"] = relay

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_connection_native_ssh import MachineConnectionNativeSSH  # noqa: PLC0415
        from ..models.machine_connection_relay import MachineConnectionRelay  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachineConnectionObject(d.pop("object"))

        id = d.pop("id")

        machine_id = d.pop("machine_id")

        provider = d.pop("provider")

        purpose = MachineConnectionPurpose(d.pop("purpose"))

        transport = MachineConnectionTransport(d.pop("transport"))

        status = d.pop("status")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        grant_expires_at = datetime.datetime.fromisoformat(d.pop("grant_expires_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        host_key = d.pop("host_key", UNSET)

        host_key_fingerprint = d.pop("host_key_fingerprint", UNSET)

        _native_ssh = d.pop("native_ssh", UNSET)
        native_ssh: MachineConnectionNativeSSH | Unset
        if isinstance(_native_ssh, Unset):
            native_ssh = UNSET
        else:
            native_ssh = MachineConnectionNativeSSH.from_dict(_native_ssh)

        _relay = d.pop("relay", UNSET)
        relay: MachineConnectionRelay | Unset
        if isinstance(_relay, Unset):
            relay = UNSET
        else:
            relay = MachineConnectionRelay.from_dict(_relay)

        machine_connection = cls(
            object_=object_,
            id=id,
            machine_id=machine_id,
            provider=provider,
            purpose=purpose,
            transport=transport,
            status=status,
            created_at=created_at,
            grant_expires_at=grant_expires_at,
            expires_at=expires_at,
            host_key=host_key,
            host_key_fingerprint=host_key_fingerprint,
            native_ssh=native_ssh,
            relay=relay,
        )

        machine_connection.additional_properties = d
        return machine_connection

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
