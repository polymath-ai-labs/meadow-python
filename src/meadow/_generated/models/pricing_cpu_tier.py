from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingCpuTier")


@_attrs_define
class PricingCpuTier:
    """One compute price tier: the CPU types billed at it, with "" for a create that names none.

    Attributes:
        cpu_types (list[str]):  Example: ['', 'zen3'].
        core_hour (str): One core of compute for one hour. Example: 0.101.
        spot_core_hour (str): One core of compute for one hour on a spot sandbox. Example: 0.0706.
    """

    cpu_types: list[str]
    core_hour: str
    spot_core_hour: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        cpu_types = self.cpu_types

        core_hour = self.core_hour

        spot_core_hour = self.spot_core_hour

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cpu_types": cpu_types,
                "core_hour": core_hour,
                "spot_core_hour": spot_core_hour,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cpu_types = cast(list[str], d.pop("cpu_types"))

        core_hour = d.pop("core_hour")

        spot_core_hour = d.pop("spot_core_hour")

        pricing_cpu_tier = cls(
            cpu_types=cpu_types,
            core_hour=core_hour,
            spot_core_hour=spot_core_hour,
        )

        pricing_cpu_tier.additional_properties = d
        return pricing_cpu_tier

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
