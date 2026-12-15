from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MachineConnectionRelay")


@_attrs_define
class MachineConnectionRelay:
    """
    Attributes:
        websocket_url (str): Relay WebSocket URL. Never place grants in this URL; send them in TLS headers or the first
            frame.
        client_grant (str): Single-use 60-second grant for the local client leg. Returned once and stored only as a
            SHA-256 hash.
        guest_grant (str): Single-use 60-second grant for the guest leg. Returned once and stored only as a SHA-256
            hash.
        grant_expires_at (datetime.datetime):
    """

    websocket_url: str = _attrs_field(repr=False)
    client_grant: str = _attrs_field(repr=False)
    guest_grant: str = _attrs_field(repr=False)
    grant_expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        websocket_url = self.websocket_url

        client_grant = self.client_grant

        guest_grant = self.guest_grant

        grant_expires_at = self.grant_expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "websocket_url": websocket_url,
                "client_grant": client_grant,
                "guest_grant": guest_grant,
                "grant_expires_at": grant_expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        websocket_url = d.pop("websocket_url")

        client_grant = d.pop("client_grant")

        guest_grant = d.pop("guest_grant")

        grant_expires_at = datetime.datetime.fromisoformat(d.pop("grant_expires_at"))

        machine_connection_relay = cls(
            websocket_url=websocket_url,
            client_grant=client_grant,
            guest_grant=guest_grant,
            grant_expires_at=grant_expires_at,
        )

        machine_connection_relay.additional_properties = d
        return machine_connection_relay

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
