from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.usage_percentiles import UsagePercentiles


T = TypeVar("T", bound="UsageSandboxProvider")


@_attrs_define
class UsageSandboxProvider:
    """Sandbox time and cost at one provider over the range.

    Attributes:
        provider (str):  Example: daytona.
        sandboxes (int): Sandboxes alive at this provider at any time in the range. Example: 3.
        sandbox_seconds (float): Seconds alive at this provider inside the range. Example: 5000.
        cpu_seconds (float): Seconds times CPUs, at the size the provider granted. A CPU is one vCPU on Daytona and one
            physical core on Modal. Example: 10000.
        memory_gib_seconds (float): Seconds times GiB of memory granted. Example: 20000.
        disk_gib_seconds (float): Seconds times GiB of disk granted. 0 where the provider did not report a disk size.
            Example: 20000.
        gpu_seconds (float): Seconds times GPUs. Example: 0.
        cost (float): Cost of the sandboxes with a known price. Example: 0.2.
        unknown_cost_records (int): Sandboxes at this provider with no price. Example: 0.
        estimated_price_cost (float): The part of `cost` that is an estimate: at a price the vendor has not confirmed,
            or for a sandbox that has ended and is still timed by Meadow's clock. Example: 0.
        estimated_price_records (int): Sandboxes whose cost is such an estimate. Example: 0.
        create_ms (UsagePercentiles): The median, the 95th and the 99th percentile of a duration in milliseconds. All
            three are 0 when no call had the duration recorded.
    """

    provider: str
    sandboxes: int
    sandbox_seconds: float
    cpu_seconds: float
    memory_gib_seconds: float
    disk_gib_seconds: float
    gpu_seconds: float
    cost: float
    unknown_cost_records: int
    estimated_price_cost: float
    estimated_price_records: int
    create_ms: UsagePercentiles
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        sandboxes = self.sandboxes

        sandbox_seconds = self.sandbox_seconds

        cpu_seconds = self.cpu_seconds

        memory_gib_seconds = self.memory_gib_seconds

        disk_gib_seconds = self.disk_gib_seconds

        gpu_seconds = self.gpu_seconds

        cost = self.cost

        unknown_cost_records = self.unknown_cost_records

        estimated_price_cost = self.estimated_price_cost

        estimated_price_records = self.estimated_price_records

        create_ms = self.create_ms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "sandboxes": sandboxes,
                "sandbox_seconds": sandbox_seconds,
                "cpu_seconds": cpu_seconds,
                "memory_gib_seconds": memory_gib_seconds,
                "disk_gib_seconds": disk_gib_seconds,
                "gpu_seconds": gpu_seconds,
                "cost": cost,
                "unknown_cost_records": unknown_cost_records,
                "estimated_price_cost": estimated_price_cost,
                "estimated_price_records": estimated_price_records,
                "create_ms": create_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_percentiles import UsagePercentiles  # noqa: PLC0415

        d = dict(src_dict)
        provider = d.pop("provider")

        sandboxes = d.pop("sandboxes")

        sandbox_seconds = d.pop("sandbox_seconds")

        cpu_seconds = d.pop("cpu_seconds")

        memory_gib_seconds = d.pop("memory_gib_seconds")

        disk_gib_seconds = d.pop("disk_gib_seconds")

        gpu_seconds = d.pop("gpu_seconds")

        cost = d.pop("cost")

        unknown_cost_records = d.pop("unknown_cost_records")

        estimated_price_cost = d.pop("estimated_price_cost")

        estimated_price_records = d.pop("estimated_price_records")

        create_ms = UsagePercentiles.from_dict(d.pop("create_ms"))

        usage_sandbox_provider = cls(
            provider=provider,
            sandboxes=sandboxes,
            sandbox_seconds=sandbox_seconds,
            cpu_seconds=cpu_seconds,
            memory_gib_seconds=memory_gib_seconds,
            disk_gib_seconds=disk_gib_seconds,
            gpu_seconds=gpu_seconds,
            cost=cost,
            unknown_cost_records=unknown_cost_records,
            estimated_price_cost=estimated_price_cost,
            estimated_price_records=estimated_price_records,
            create_ms=create_ms,
        )

        usage_sandbox_provider.additional_properties = d
        return usage_sandbox_provider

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
