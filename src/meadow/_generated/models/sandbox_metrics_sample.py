from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sandbox_metrics_sample_cpu import SandboxMetricsSampleCpu
    from ..models.sandbox_metrics_sample_disk import SandboxMetricsSampleDisk
    from ..models.sandbox_metrics_sample_memory import SandboxMetricsSampleMemory


T = TypeVar("T", bound="SandboxMetricsSample")


@_attrs_define
class SandboxMetricsSample:
    """One historical CPU, memory and disk sample in a metrics range query.

    Attributes:
        sampled_at (datetime.datetime): When the sample was taken.
        cpu (SandboxMetricsSampleCpu):
        memory (SandboxMetricsSampleMemory):
        disk (SandboxMetricsSampleDisk):
    """

    sampled_at: datetime.datetime
    cpu: SandboxMetricsSampleCpu
    memory: SandboxMetricsSampleMemory
    disk: SandboxMetricsSampleDisk
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        sampled_at = self.sampled_at.isoformat()

        cpu = self.cpu.to_dict()

        memory = self.memory.to_dict()

        disk = self.disk.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sampled_at": sampled_at,
                "cpu": cpu,
                "memory": memory,
                "disk": disk,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_metrics_sample_cpu import SandboxMetricsSampleCpu  # noqa: PLC0415
        from ..models.sandbox_metrics_sample_disk import SandboxMetricsSampleDisk  # noqa: PLC0415
        from ..models.sandbox_metrics_sample_memory import SandboxMetricsSampleMemory  # noqa: PLC0415

        d = dict(src_dict)
        sampled_at = datetime.datetime.fromisoformat(d.pop("sampled_at"))

        cpu = SandboxMetricsSampleCpu.from_dict(d.pop("cpu"))

        memory = SandboxMetricsSampleMemory.from_dict(d.pop("memory"))

        disk = SandboxMetricsSampleDisk.from_dict(d.pop("disk"))

        sandbox_metrics_sample = cls(
            sampled_at=sampled_at,
            cpu=cpu,
            memory=memory,
            disk=disk,
        )

        sandbox_metrics_sample.additional_properties = d
        return sandbox_metrics_sample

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
