from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.machine_metrics_sample_cpu import MachineMetricsSampleCpu
    from ..models.machine_metrics_sample_disk import MachineMetricsSampleDisk
    from ..models.machine_metrics_sample_memory import MachineMetricsSampleMemory


T = TypeVar("T", bound="MachineMetricsSample")


@_attrs_define
class MachineMetricsSample:
    """One historical CPU, memory and disk sample in a metrics range query.

    Attributes:
        sampled_at (datetime.datetime): When the sample was taken.
        cpu (MachineMetricsSampleCpu):
        memory (MachineMetricsSampleMemory):
        disk (MachineMetricsSampleDisk):
    """

    sampled_at: datetime.datetime
    cpu: MachineMetricsSampleCpu
    memory: MachineMetricsSampleMemory
    disk: MachineMetricsSampleDisk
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
        from ..models.machine_metrics_sample_cpu import MachineMetricsSampleCpu  # noqa: PLC0415
        from ..models.machine_metrics_sample_disk import MachineMetricsSampleDisk  # noqa: PLC0415
        from ..models.machine_metrics_sample_memory import MachineMetricsSampleMemory  # noqa: PLC0415

        d = dict(src_dict)
        sampled_at = datetime.datetime.fromisoformat(d.pop("sampled_at"))

        cpu = MachineMetricsSampleCpu.from_dict(d.pop("cpu"))

        memory = MachineMetricsSampleMemory.from_dict(d.pop("memory"))

        disk = MachineMetricsSampleDisk.from_dict(d.pop("disk"))

        machine_metrics_sample = cls(
            sampled_at=sampled_at,
            cpu=cpu,
            memory=memory,
            disk=disk,
        )

        machine_metrics_sample.additional_properties = d
        return machine_metrics_sample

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
