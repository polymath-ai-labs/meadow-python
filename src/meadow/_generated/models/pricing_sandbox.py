from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pricing_gpu import PricingGpu


T = TypeVar("T", bound="PricingSandbox")


@_attrs_define
class PricingSandbox:
    """A sandbox vendor's prices, in US dollars per hour.

    Attributes:
        provider (str):  Example: modal.
        cpu_hour (str): One vCPU for one hour. Example: 0.141912.
        memory_gib_hour (str): One GiB of memory for one hour. Example: 0.024012.
        disk_gib_hour (str): One GiB of disk for one hour. Example: 0.
        gpus (list[PricingGpu]):
        source (str):
        checked (datetime.date):
        confirmed (bool):
    """

    provider: str
    cpu_hour: str
    memory_gib_hour: str
    disk_gib_hour: str
    gpus: list[PricingGpu]
    source: str
    checked: datetime.date
    confirmed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        cpu_hour = self.cpu_hour

        memory_gib_hour = self.memory_gib_hour

        disk_gib_hour = self.disk_gib_hour

        gpus = []
        for gpus_item_data in self.gpus:
            gpus_item = gpus_item_data.to_dict()
            gpus.append(gpus_item)

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "cpu_hour": cpu_hour,
                "memory_gib_hour": memory_gib_hour,
                "disk_gib_hour": disk_gib_hour,
                "gpus": gpus,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_gpu import PricingGpu  # noqa: PLC0415

        d = dict(src_dict)
        provider = d.pop("provider")

        cpu_hour = d.pop("cpu_hour")

        memory_gib_hour = d.pop("memory_gib_hour")

        disk_gib_hour = d.pop("disk_gib_hour")

        gpus = []
        _gpus = d.pop("gpus")
        for gpus_item_data in _gpus:
            gpus_item = PricingGpu.from_dict(gpus_item_data)

            gpus.append(gpus_item)

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        pricing_sandbox = cls(
            provider=provider,
            cpu_hour=cpu_hour,
            memory_gib_hour=memory_gib_hour,
            disk_gib_hour=disk_gib_hour,
            gpus=gpus,
            source=source,
            checked=checked,
            confirmed=confirmed,
        )

        pricing_sandbox.additional_properties = d
        return pricing_sandbox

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
