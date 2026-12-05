from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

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
        cost (float): What this provider reported billing for the sandboxes that ended inside the range. Example: 0.2.
        unknown_cost_records (int): Sandboxes at this provider that ended inside the range with no cost from the
            provider. Example: 0.
        create_ms (UsagePercentiles): The median, the 95th and the 99th percentile of a duration in milliseconds. All
            three are 0 when no call had the duration recorded.
        egress_bytes (int | Unset): Bytes sent out by the provider sandboxes that ended inside the range, as
            `network_usage` counts them. Sandboxes with no figure add nothing: see `unknown_network_records`. Example:
            200000000.
        ingress_bytes (int | Unset): Bytes received by the same sandboxes. Example: 900000.
        egress_cost (float | Unset): Their `egress_cost`: the bytes sent out at the provider's list egress price.
            Meadow's figure, not in `cost`. Example: 0.007.
        unknown_network_records (int | Unset): Provider sandboxes that served, ended inside the range and have no
            network figure, such as every Daytona sandbox. They add nothing to the byte and cost figures. Example: 0.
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
    create_ms: UsagePercentiles
    egress_bytes: int | Unset = UNSET
    ingress_bytes: int | Unset = UNSET
    egress_cost: float | Unset = UNSET
    unknown_network_records: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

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

        create_ms = self.create_ms.to_dict()

        egress_bytes = self.egress_bytes

        ingress_bytes = self.ingress_bytes

        egress_cost = self.egress_cost

        unknown_network_records = self.unknown_network_records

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
                "create_ms": create_ms,
            }
        )
        if egress_bytes is not UNSET:
            field_dict["egress_bytes"] = egress_bytes
        if ingress_bytes is not UNSET:
            field_dict["ingress_bytes"] = ingress_bytes
        if egress_cost is not UNSET:
            field_dict["egress_cost"] = egress_cost
        if unknown_network_records is not UNSET:
            field_dict["unknown_network_records"] = unknown_network_records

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

        create_ms = UsagePercentiles.from_dict(d.pop("create_ms"))

        egress_bytes = d.pop("egress_bytes", UNSET)

        ingress_bytes = d.pop("ingress_bytes", UNSET)

        egress_cost = d.pop("egress_cost", UNSET)

        unknown_network_records = d.pop("unknown_network_records", UNSET)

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
            create_ms=create_ms,
            egress_bytes=egress_bytes,
            ingress_bytes=ingress_bytes,
            egress_cost=egress_cost,
            unknown_network_records=unknown_network_records,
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
