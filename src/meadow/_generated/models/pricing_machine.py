from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_gpu import PricingGpu
    from ..models.pricing_machine_fee import PricingMachineFee
    from ..models.pricing_machine_region import PricingMachineRegion
    from ..models.pricing_machine_size import PricingMachineSize


T = TypeVar("T", bound="PricingMachine")


@_attrs_define
class PricingMachine:
    """A machine provider's prices, in US dollars per hour.

    Attributes:
        provider (str):  Example: modal.
        cpu_hour (str): One vCPU for one hour. Example: 0.141912.
        memory_gib_hour (str): One GiB of memory for one hour. Example: 0.024012.
        disk_gib_hour (str): One GiB of disk for one hour. Example: 0.
        gpus (list[PricingGpu]):
        source (str):
        checked (datetime.date):
        confirmed (bool):
        regions (list[PricingMachineRegion] | Unset): Set for a provider whose rates differ by region (Vercel).
            `cpu_hour` and
            `memory_gib_hour` above are its default region's. A machine whose region
            Meadow does not know is held at the highest rates listed here.
        snapshot_gib_month (str | Unset): One GiB of snapshot storage for one month, for a provider that charges for it
            (Vercel). Meadow does not charge it to a machine or count it toward a limit.
             Example: 0.08.
        sizes (list[PricingMachineSize] | Unset): Set for a provider that sells fixed sizes rather than vCPUs and memory
            apart (Boat), smallest first. `cpu_hour` and `memory_gib_hour` above
            are then `0`. A create is priced as the smallest size that holds its
            vCPUs and memory.
        fees (list[PricingMachineFee] | Unset): The provider's charges that are not a rate per hour of a running
            machine: a fee per create or start, snapshot, standby or paused disk
            storage, data transfer, drives. Meadow lists them and does not hold or
            charge them. A provider's egress price is also in `GET /v1/providers`.
        valid_until (datetime.date | Unset): The last day the provider's page says these rates apply, such as a
            launch price. From the next day (UTC) the provider is in
            `stale_providers` (and its deprecated alias `stale_vendors`), and a
            machine create holds no rate for it, so a key
            with a dollar limit or a project with a hard budget is refused with
            403 `key_spend_price_unknown`, as is an always-on create, until the
            row is read again.
    """

    provider: str
    cpu_hour: str
    memory_gib_hour: str
    disk_gib_hour: str
    gpus: list[PricingGpu]
    source: str
    checked: datetime.date
    confirmed: bool
    regions: list[PricingMachineRegion] | Unset = UNSET
    snapshot_gib_month: str | Unset = UNSET
    sizes: list[PricingMachineSize] | Unset = UNSET
    fees: list[PricingMachineFee] | Unset = UNSET
    valid_until: datetime.date | Unset = UNSET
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

        regions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = []
            for regions_item_data in self.regions:
                regions_item = regions_item_data.to_dict()
                regions.append(regions_item)

        snapshot_gib_month = self.snapshot_gib_month

        sizes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sizes, Unset):
            sizes = []
            for sizes_item_data in self.sizes:
                sizes_item = sizes_item_data.to_dict()
                sizes.append(sizes_item)

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        valid_until: str | Unset = UNSET
        if not isinstance(self.valid_until, Unset):
            valid_until = self.valid_until.isoformat()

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
        if regions is not UNSET:
            field_dict["regions"] = regions
        if snapshot_gib_month is not UNSET:
            field_dict["snapshot_gib_month"] = snapshot_gib_month
        if sizes is not UNSET:
            field_dict["sizes"] = sizes
        if fees is not UNSET:
            field_dict["fees"] = fees
        if valid_until is not UNSET:
            field_dict["valid_until"] = valid_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_gpu import PricingGpu  # noqa: PLC0415
        from ..models.pricing_machine_fee import PricingMachineFee  # noqa: PLC0415
        from ..models.pricing_machine_region import PricingMachineRegion  # noqa: PLC0415
        from ..models.pricing_machine_size import PricingMachineSize  # noqa: PLC0415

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

        _regions = d.pop("regions", UNSET)
        regions: list[PricingMachineRegion] | Unset = UNSET
        if _regions is not UNSET:
            regions = []
            for regions_item_data in _regions:
                regions_item = PricingMachineRegion.from_dict(regions_item_data)

                regions.append(regions_item)

        snapshot_gib_month = d.pop("snapshot_gib_month", UNSET)

        _sizes = d.pop("sizes", UNSET)
        sizes: list[PricingMachineSize] | Unset = UNSET
        if _sizes is not UNSET:
            sizes = []
            for sizes_item_data in _sizes:
                sizes_item = PricingMachineSize.from_dict(sizes_item_data)

                sizes.append(sizes_item)

        _fees = d.pop("fees", UNSET)
        fees: list[PricingMachineFee] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = PricingMachineFee.from_dict(fees_item_data)

                fees.append(fees_item)

        _valid_until = d.pop("valid_until", UNSET)
        valid_until: datetime.date | Unset
        if isinstance(_valid_until, Unset):
            valid_until = UNSET
        else:
            valid_until = datetime.date.fromisoformat(_valid_until)

        pricing_machine = cls(
            provider=provider,
            cpu_hour=cpu_hour,
            memory_gib_hour=memory_gib_hour,
            disk_gib_hour=disk_gib_hour,
            gpus=gpus,
            source=source,
            checked=checked,
            confirmed=confirmed,
            regions=regions,
            snapshot_gib_month=snapshot_gib_month,
            sizes=sizes,
            fees=fees,
            valid_until=valid_until,
        )

        pricing_machine.additional_properties = d
        return pricing_machine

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
