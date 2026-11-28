from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UsageSandboxGpu")


@_attrs_define
class UsageSandboxGpu:
    """GPU time for one GPU class at one provider over the range.

    Attributes:
        gpu_type (str): The GPU class the provider served. Example: H100.
        provider (str):  Example: modal.
        gpu_seconds (float): Seconds times GPUs. Divide by 3600 for GPU hours. Example: 7000.
        cost (float): Cost of those sandboxes, CPU, memory and disk included. Example: 8.0.
        unknown_cost_records (int): Sandboxes of this class that have no cost. They are not in `cost`. Example: 0.
        estimated_price_cost (float): The part of `cost` that is an estimate: sandboxes with `cost_status`
            `price_estimated`. Example: 0.
        estimated_price_records (int): How many sandboxes of this class have an estimated cost. Example: 0.
    """

    gpu_type: str
    provider: str
    gpu_seconds: float
    cost: float
    unknown_cost_records: int
    estimated_price_cost: float
    estimated_price_records: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gpu_type = self.gpu_type

        provider = self.provider

        gpu_seconds = self.gpu_seconds

        cost = self.cost

        unknown_cost_records = self.unknown_cost_records

        estimated_price_cost = self.estimated_price_cost

        estimated_price_records = self.estimated_price_records

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gpu_type": gpu_type,
                "provider": provider,
                "gpu_seconds": gpu_seconds,
                "cost": cost,
                "unknown_cost_records": unknown_cost_records,
                "estimated_price_cost": estimated_price_cost,
                "estimated_price_records": estimated_price_records,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gpu_type = d.pop("gpu_type")

        provider = d.pop("provider")

        gpu_seconds = d.pop("gpu_seconds")

        cost = d.pop("cost")

        unknown_cost_records = d.pop("unknown_cost_records")

        estimated_price_cost = d.pop("estimated_price_cost")

        estimated_price_records = d.pop("estimated_price_records")

        usage_sandbox_gpu = cls(
            gpu_type=gpu_type,
            provider=provider,
            gpu_seconds=gpu_seconds,
            cost=cost,
            unknown_cost_records=unknown_cost_records,
            estimated_price_cost=estimated_price_cost,
            estimated_price_records=estimated_price_records,
        )

        usage_sandbox_gpu.additional_properties = d
        return usage_sandbox_gpu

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
