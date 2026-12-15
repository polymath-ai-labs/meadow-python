from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_metrics_object import MachineMetricsObject
from ..models.machine_metrics_source import MachineMetricsSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_metrics_cpu import MachineMetricsCpu
    from ..models.machine_metrics_disk import MachineMetricsDisk
    from ..models.machine_metrics_memory import MachineMetricsMemory
    from ..models.machine_metrics_sample import MachineMetricsSample
    from ..models.machine_oom_kill import MachineOOMKill
    from ..models.machine_resource_pressure import MachineResourcePressure


T = TypeVar("T", bound="MachineMetrics")


@_attrs_define
class MachineMetrics:
    """One sample of a running machine's CPU, memory and disk use. A figure Meadow cannot work out is `null`.

    Attributes:
        object_ (MachineMetricsObject):
        machine_id (str):
        provider (str): The provider that runs the machine.
        source (MachineMetricsSource): `provider` is the provider's own metrics call. `guest` is Meadow's script inside
            the machine, which reads the cgroup and `/proc` files and `df /`.
        sampled_at (datetime.datetime): When the sample was taken.
        cpu (MachineMetricsCpu):
        memory (MachineMetricsMemory):
        disk (MachineMetricsDisk):
        oom_kills (list[MachineOOMKill] | Unset): Out-of-memory kills recorded since guest boot (E2B `envd`, behind
            `sandbox-metrics-extended`). Omitted when the provider does not report them.
        samples (list[MachineMetricsSample] | Unset): Historical samples in the requested `start` to `end` range (behind
            `sandbox-metrics-extended`). Omitted when no range was requested.
        resource_pressure (MachineResourcePressure | Unset): Read-only advisory memory and disk pressure evaluation for
            a running machine (behind `machine-resource-pressure-advisory`). Never triggers automatic shutdowns, resizes, or
            outbound alerts.
    """

    object_: MachineMetricsObject
    machine_id: str
    provider: str
    source: MachineMetricsSource
    sampled_at: datetime.datetime
    cpu: MachineMetricsCpu
    memory: MachineMetricsMemory
    disk: MachineMetricsDisk
    oom_kills: list[MachineOOMKill] | Unset = UNSET
    samples: list[MachineMetricsSample] | Unset = UNSET
    resource_pressure: MachineResourcePressure | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        machine_id = self.machine_id

        provider = self.provider

        source = self.source.value

        sampled_at = self.sampled_at.isoformat()

        cpu = self.cpu.to_dict()

        memory = self.memory.to_dict()

        disk = self.disk.to_dict()

        oom_kills: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.oom_kills, Unset):
            oom_kills = []
            for oom_kills_item_data in self.oom_kills:
                oom_kills_item = oom_kills_item_data.to_dict()
                oom_kills.append(oom_kills_item)

        samples: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.samples, Unset):
            samples = []
            for samples_item_data in self.samples:
                samples_item = samples_item_data.to_dict()
                samples.append(samples_item)

        resource_pressure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_pressure, Unset):
            resource_pressure = self.resource_pressure.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "machine_id": machine_id,
                "provider": provider,
                "source": source,
                "sampled_at": sampled_at,
                "cpu": cpu,
                "memory": memory,
                "disk": disk,
            }
        )
        if oom_kills is not UNSET:
            field_dict["oom_kills"] = oom_kills
        if samples is not UNSET:
            field_dict["samples"] = samples
        if resource_pressure is not UNSET:
            field_dict["resource_pressure"] = resource_pressure

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_metrics_cpu import MachineMetricsCpu  # noqa: PLC0415
        from ..models.machine_metrics_disk import MachineMetricsDisk  # noqa: PLC0415
        from ..models.machine_metrics_memory import MachineMetricsMemory  # noqa: PLC0415
        from ..models.machine_metrics_sample import MachineMetricsSample  # noqa: PLC0415
        from ..models.machine_oom_kill import MachineOOMKill  # noqa: PLC0415
        from ..models.machine_resource_pressure import MachineResourcePressure  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachineMetricsObject(d.pop("object"))

        machine_id = d.pop("machine_id")

        provider = d.pop("provider")

        source = MachineMetricsSource(d.pop("source"))

        sampled_at = datetime.datetime.fromisoformat(d.pop("sampled_at"))

        cpu = MachineMetricsCpu.from_dict(d.pop("cpu"))

        memory = MachineMetricsMemory.from_dict(d.pop("memory"))

        disk = MachineMetricsDisk.from_dict(d.pop("disk"))

        _oom_kills = d.pop("oom_kills", UNSET)
        oom_kills: list[MachineOOMKill] | Unset = UNSET
        if _oom_kills is not UNSET:
            oom_kills = []
            for oom_kills_item_data in _oom_kills:
                oom_kills_item = MachineOOMKill.from_dict(oom_kills_item_data)

                oom_kills.append(oom_kills_item)

        _samples = d.pop("samples", UNSET)
        samples: list[MachineMetricsSample] | Unset = UNSET
        if _samples is not UNSET:
            samples = []
            for samples_item_data in _samples:
                samples_item = MachineMetricsSample.from_dict(samples_item_data)

                samples.append(samples_item)

        _resource_pressure = d.pop("resource_pressure", UNSET)
        resource_pressure: MachineResourcePressure | Unset
        if isinstance(_resource_pressure, Unset):
            resource_pressure = UNSET
        else:
            resource_pressure = MachineResourcePressure.from_dict(_resource_pressure)

        machine_metrics = cls(
            object_=object_,
            machine_id=machine_id,
            provider=provider,
            source=source,
            sampled_at=sampled_at,
            cpu=cpu,
            memory=memory,
            disk=disk,
            oom_kills=oom_kills,
            samples=samples,
            resource_pressure=resource_pressure,
        )

        machine_metrics.additional_properties = d
        return machine_metrics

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
