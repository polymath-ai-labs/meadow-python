from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingSandboxRegion")


@_attrs_define
class PricingSandboxRegion:
    """A sandbox provider's CPU and memory prices in one region, in US dollars per hour.

    Attributes:
        region (str):  Example: iad1.
        cpu_hour (str):  Example: 0.128.
        memory_gib_hour (str):  Example: 0.0212.
    """

    region: str
    cpu_hour: str
    memory_gib_hour: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        region = self.region

        cpu_hour = self.cpu_hour

        memory_gib_hour = self.memory_gib_hour

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "region": region,
                "cpu_hour": cpu_hour,
                "memory_gib_hour": memory_gib_hour,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region = d.pop("region")

        cpu_hour = d.pop("cpu_hour")

        memory_gib_hour = d.pop("memory_gib_hour")

        pricing_sandbox_region = cls(
            region=region,
            cpu_hour=cpu_hour,
            memory_gib_hour=memory_gib_hour,
        )

        pricing_sandbox_region.additional_properties = d
        return pricing_sandbox_region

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
