from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecPortInfo")


@_attrs_define
class ExecPortInfo:
    """
    Attributes:
        port (int): Listening port number.
        protocol (str | Unset): Transport protocol (`tcp` or `udp`).
        address (str | Unset): Bound local address.
        state (str | Unset): Socket state (for example `LISTEN`).
    """

    port: int
    protocol: str | Unset = UNSET
    address: str | Unset = UNSET
    state: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        port = self.port

        protocol = self.protocol

        address = self.address

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "port": port,
            }
        )
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if address is not UNSET:
            field_dict["address"] = address
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        port = d.pop("port")

        protocol = d.pop("protocol", UNSET)

        address = d.pop("address", UNSET)

        state = d.pop("state", UNSET)

        exec_port_info = cls(
            port=port,
            protocol=protocol,
            address=address,
            state=state,
        )

        exec_port_info.additional_properties = d
        return exec_port_info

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
