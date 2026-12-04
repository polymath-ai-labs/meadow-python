from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.exec_port_list_object import ExecPortListObject

if TYPE_CHECKING:
    from ..models.exec_port_info import ExecPortInfo


T = TypeVar("T", bound="ExecPortList")


@_attrs_define
class ExecPortList:
    """
    Attributes:
        object_ (ExecPortListObject):
        exec_id (str):
        pid (int):
        ports (list[ExecPortInfo]):
    """

    object_: ExecPortListObject
    exec_id: str
    pid: int
    ports: list[ExecPortInfo]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        exec_id = self.exec_id

        pid = self.pid

        ports = []
        for ports_item_data in self.ports:
            ports_item = ports_item_data.to_dict()
            ports.append(ports_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "exec_id": exec_id,
                "pid": pid,
                "ports": ports,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.exec_port_info import ExecPortInfo  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ExecPortListObject(d.pop("object"))

        exec_id = d.pop("exec_id")

        pid = d.pop("pid")

        ports = []
        _ports = d.pop("ports")
        for ports_item_data in _ports:
            ports_item = ExecPortInfo.from_dict(ports_item_data)

            ports.append(ports_item)

        exec_port_list = cls(
            object_=object_,
            exec_id=exec_id,
            pid=pid,
            ports=ports,
        )

        exec_port_list.additional_properties = d
        return exec_port_list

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
