from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingSandboxSize")


@_attrs_define
class PricingSandboxSize:
    """One fixed sandbox size and its price, in US dollars per hour.

    Attributes:
        size (str):  Example: default.
        cpu (int): vCPUs. Example: 4.
        memory_gib (int): Memory in GiB. Example: 8.
        hour (str):  Example: 0.036.
    """

    size: str
    cpu: int
    memory_gib: int
    hour: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        size = self.size

        cpu = self.cpu

        memory_gib = self.memory_gib

        hour = self.hour

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "size": size,
                "cpu": cpu,
                "memory_gib": memory_gib,
                "hour": hour,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        size = d.pop("size")

        cpu = d.pop("cpu")

        memory_gib = d.pop("memory_gib")

        hour = d.pop("hour")

        pricing_sandbox_size = cls(
            size=size,
            cpu=cpu,
            memory_gib=memory_gib,
            hour=hour,
        )

        pricing_sandbox_size.additional_properties = d
        return pricing_sandbox_size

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
