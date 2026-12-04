from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pricing_cpu_tier import PricingCpuTier
    from ..models.pricing_region_multiplier import PricingRegionMultiplier


T = TypeVar("T", bound="PricingSandboxClass")


@_attrs_define
class PricingSandboxClass:
    """The hourly rates of one sandbox class, in US dollars: (cores x the core rate of the CPU type's tier + GiB of memory
    x the memory rate + GiB of persistent disk x persistent_disk_gib_hour) x the multiplier of the region the create
    names.

        Attributes:
            provider (str):  Example: daytona.
            class_ (str): The sandbox class. Example: linux-v2.
            cpu_tiers (list[PricingCpuTier]):
            memory_gib_hour (str): One GiB of memory for one hour. Example: 0.0162.
            spot_memory_gib_hour (str): One GiB of memory for one hour on a spot sandbox. Example: 0.0113.
            persistent_disk_gib_hour (str): One GiB of persistent disk for one hour. Example: 0.000108.
            region_multipliers (list[PricingRegionMultiplier]):
            source (str):
            checked (datetime.date):
            confirmed (bool):
    """

    provider: str
    class_: str
    cpu_tiers: list[PricingCpuTier]
    memory_gib_hour: str
    spot_memory_gib_hour: str
    persistent_disk_gib_hour: str
    region_multipliers: list[PricingRegionMultiplier]
    source: str
    checked: datetime.date
    confirmed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        class_ = self.class_

        cpu_tiers = []
        for cpu_tiers_item_data in self.cpu_tiers:
            cpu_tiers_item = cpu_tiers_item_data.to_dict()
            cpu_tiers.append(cpu_tiers_item)

        memory_gib_hour = self.memory_gib_hour

        spot_memory_gib_hour = self.spot_memory_gib_hour

        persistent_disk_gib_hour = self.persistent_disk_gib_hour

        region_multipliers = []
        for region_multipliers_item_data in self.region_multipliers:
            region_multipliers_item = region_multipliers_item_data.to_dict()
            region_multipliers.append(region_multipliers_item)

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "class": class_,
                "cpu_tiers": cpu_tiers,
                "memory_gib_hour": memory_gib_hour,
                "spot_memory_gib_hour": spot_memory_gib_hour,
                "persistent_disk_gib_hour": persistent_disk_gib_hour,
                "region_multipliers": region_multipliers,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_cpu_tier import PricingCpuTier  # noqa: PLC0415
        from ..models.pricing_region_multiplier import PricingRegionMultiplier  # noqa: PLC0415

        d = dict(src_dict)
        provider = d.pop("provider")

        class_ = d.pop("class")

        cpu_tiers = []
        _cpu_tiers = d.pop("cpu_tiers")
        for cpu_tiers_item_data in _cpu_tiers:
            cpu_tiers_item = PricingCpuTier.from_dict(cpu_tiers_item_data)

            cpu_tiers.append(cpu_tiers_item)

        memory_gib_hour = d.pop("memory_gib_hour")

        spot_memory_gib_hour = d.pop("spot_memory_gib_hour")

        persistent_disk_gib_hour = d.pop("persistent_disk_gib_hour")

        region_multipliers = []
        _region_multipliers = d.pop("region_multipliers")
        for region_multipliers_item_data in _region_multipliers:
            region_multipliers_item = PricingRegionMultiplier.from_dict(region_multipliers_item_data)

            region_multipliers.append(region_multipliers_item)

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        pricing_sandbox_class = cls(
            provider=provider,
            class_=class_,
            cpu_tiers=cpu_tiers,
            memory_gib_hour=memory_gib_hour,
            spot_memory_gib_hour=spot_memory_gib_hour,
            persistent_disk_gib_hour=persistent_disk_gib_hour,
            region_multipliers=region_multipliers,
            source=source,
            checked=checked,
            confirmed=confirmed,
        )

        pricing_sandbox_class.additional_properties = d
        return pricing_sandbox_class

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
