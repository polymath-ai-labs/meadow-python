from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingReservedMachine")


@_attrs_define
class PricingReservedMachine:
    """The hourly rates a running machine may be billed on a reserved machine of one model, on top of the machine: (cores x
    (core_hour + os_core_hour) + GiB of memory x memory_gib_hour) x region_multiplier, in US dollars. All 0 means no
    running rate is held or charged.

        Attributes:
            provider (str):  Example: daytona.
            machine (str): The machine model. Example: m4-10c-16g.
            core_hour (str): One core of compute for one hour. Example: 0.
            os_core_hour (str): The operating system on one core for one hour. Example: 0.
            memory_gib_hour (str): One GiB of memory for one hour. Example: 0.
            region_multiplier (str): The provider's price multiplier in the machine's regions. Example: 0.
            source (str):
            checked (datetime.date):
            confirmed (bool):
            persistent_disk_gib_hour (str | Unset): One GiB of a persistent machine's disk for one hour, kept while the
                machine runs or is stopped, region multiplier included. Left out when the provider keeps no disk on the machine.
                The Daytona Mac rows carry a placeholder until a Daytona bill shows the rate. Example: 0.000216.
            persistent_disk_confirmed (bool | Unset): Whether a provider bill confirmed `persistent_disk_gib_hour`. While it
                is false, a persistent create under a dollar limit or a hard budget is refused with 403
                `key_spend_price_unknown`.
            period_price (str | Unset): The US dollars of one reservation period of the machine, period_seconds long: what
                Meadow holds and charges when a create buys one. A create buys nothing when the provider's live price is above
                it. Example: 32.43.
            period_seconds (int | Unset): The length of one reservation period. Example: 90000.
    """

    provider: str
    machine: str
    core_hour: str
    os_core_hour: str
    memory_gib_hour: str
    region_multiplier: str
    source: str
    checked: datetime.date
    confirmed: bool
    persistent_disk_gib_hour: str | Unset = UNSET
    persistent_disk_confirmed: bool | Unset = UNSET
    period_price: str | Unset = UNSET
    period_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        machine = self.machine

        core_hour = self.core_hour

        os_core_hour = self.os_core_hour

        memory_gib_hour = self.memory_gib_hour

        region_multiplier = self.region_multiplier

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        persistent_disk_gib_hour = self.persistent_disk_gib_hour

        persistent_disk_confirmed = self.persistent_disk_confirmed

        period_price = self.period_price

        period_seconds = self.period_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "machine": machine,
                "core_hour": core_hour,
                "os_core_hour": os_core_hour,
                "memory_gib_hour": memory_gib_hour,
                "region_multiplier": region_multiplier,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if persistent_disk_gib_hour is not UNSET:
            field_dict["persistent_disk_gib_hour"] = persistent_disk_gib_hour
        if persistent_disk_confirmed is not UNSET:
            field_dict["persistent_disk_confirmed"] = persistent_disk_confirmed
        if period_price is not UNSET:
            field_dict["period_price"] = period_price
        if period_seconds is not UNSET:
            field_dict["period_seconds"] = period_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        machine = d.pop("machine")

        core_hour = d.pop("core_hour")

        os_core_hour = d.pop("os_core_hour")

        memory_gib_hour = d.pop("memory_gib_hour")

        region_multiplier = d.pop("region_multiplier")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        persistent_disk_gib_hour = d.pop("persistent_disk_gib_hour", UNSET)

        persistent_disk_confirmed = d.pop("persistent_disk_confirmed", UNSET)

        period_price = d.pop("period_price", UNSET)

        period_seconds = d.pop("period_seconds", UNSET)

        pricing_reserved_machine = cls(
            provider=provider,
            machine=machine,
            core_hour=core_hour,
            os_core_hour=os_core_hour,
            memory_gib_hour=memory_gib_hour,
            region_multiplier=region_multiplier,
            source=source,
            checked=checked,
            confirmed=confirmed,
            persistent_disk_gib_hour=persistent_disk_gib_hour,
            persistent_disk_confirmed=persistent_disk_confirmed,
            period_price=period_price,
            period_seconds=period_seconds,
        )

        pricing_reserved_machine.additional_properties = d
        return pricing_reserved_machine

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
