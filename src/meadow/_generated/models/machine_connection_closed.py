from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_connection_closed_object import MachineConnectionClosedObject

T = TypeVar("T", bound="MachineConnectionClosed")


@_attrs_define
class MachineConnectionClosed:
    """
    Attributes:
        object_ (MachineConnectionClosedObject):
        id (str):  Example: conn_0000a1b2.
        machine_id (str):  Example: mch_0000a1b2.
        status (str):  Example: closed.
        revoked (bool):
    """

    object_: MachineConnectionClosedObject
    id: str
    machine_id: str
    status: str
    revoked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        machine_id = self.machine_id

        status = self.status

        revoked = self.revoked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "machine_id": machine_id,
                "status": status,
                "revoked": revoked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineConnectionClosedObject(d.pop("object"))

        id = d.pop("id")

        machine_id = d.pop("machine_id")

        status = d.pop("status")

        revoked = d.pop("revoked")

        machine_connection_closed = cls(
            object_=object_,
            id=id,
            machine_id=machine_id,
            status=status,
            revoked=revoked,
        )

        machine_connection_closed.additional_properties = d
        return machine_connection_closed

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
