from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_metrics_object import SandboxMetricsObject
from ..models.sandbox_metrics_source import SandboxMetricsSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_metrics_cpu import SandboxMetricsCpu
    from ..models.sandbox_metrics_disk import SandboxMetricsDisk
    from ..models.sandbox_metrics_memory import SandboxMetricsMemory
    from ..models.sandbox_metrics_sample import SandboxMetricsSample
    from ..models.sandbox_oom_kill import SandboxOOMKill


T = TypeVar("T", bound="SandboxMetrics")


@_attrs_define
class SandboxMetrics:
    """One sample of a running sandbox's CPU, memory and disk use. A figure Meadow cannot work out is `null`.

    Attributes:
        object_ (SandboxMetricsObject):
        sandbox_id (str):
        provider (str): The provider that runs the sandbox.
        source (SandboxMetricsSource): `provider` is the provider's own metrics call. `guest` is Meadow's script inside
            the sandbox, which reads the cgroup and `/proc` files and `df /`.
        sampled_at (datetime.datetime): When the sample was taken.
        cpu (SandboxMetricsCpu):
        memory (SandboxMetricsMemory):
        disk (SandboxMetricsDisk):
        oom_kills (list[SandboxOOMKill] | Unset): Out-of-memory kills recorded since guest boot (E2B `envd`, behind
            `sandbox-metrics-extended`). Omitted when the provider does not report them.
        samples (list[SandboxMetricsSample] | Unset): Historical samples in the requested `start` to `end` range (behind
            `sandbox-metrics-extended`). Omitted when no range was requested.
    """

    object_: SandboxMetricsObject
    sandbox_id: str
    provider: str
    source: SandboxMetricsSource
    sampled_at: datetime.datetime
    cpu: SandboxMetricsCpu
    memory: SandboxMetricsMemory
    disk: SandboxMetricsDisk
    oom_kills: list[SandboxOOMKill] | Unset = UNSET
    samples: list[SandboxMetricsSample] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        sandbox_id = self.sandbox_id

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "sandbox_id": sandbox_id,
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_metrics_cpu import SandboxMetricsCpu  # noqa: PLC0415
        from ..models.sandbox_metrics_disk import SandboxMetricsDisk  # noqa: PLC0415
        from ..models.sandbox_metrics_memory import SandboxMetricsMemory  # noqa: PLC0415
        from ..models.sandbox_metrics_sample import SandboxMetricsSample  # noqa: PLC0415
        from ..models.sandbox_oom_kill import SandboxOOMKill  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SandboxMetricsObject(d.pop("object"))

        sandbox_id = d.pop("sandbox_id")

        provider = d.pop("provider")

        source = SandboxMetricsSource(d.pop("source"))

        sampled_at = datetime.datetime.fromisoformat(d.pop("sampled_at"))

        cpu = SandboxMetricsCpu.from_dict(d.pop("cpu"))

        memory = SandboxMetricsMemory.from_dict(d.pop("memory"))

        disk = SandboxMetricsDisk.from_dict(d.pop("disk"))

        _oom_kills = d.pop("oom_kills", UNSET)
        oom_kills: list[SandboxOOMKill] | Unset = UNSET
        if _oom_kills is not UNSET:
            oom_kills = []
            for oom_kills_item_data in _oom_kills:
                oom_kills_item = SandboxOOMKill.from_dict(oom_kills_item_data)

                oom_kills.append(oom_kills_item)

        _samples = d.pop("samples", UNSET)
        samples: list[SandboxMetricsSample] | Unset = UNSET
        if _samples is not UNSET:
            samples = []
            for samples_item_data in _samples:
                samples_item = SandboxMetricsSample.from_dict(samples_item_data)

                samples.append(samples_item)

        sandbox_metrics = cls(
            object_=object_,
            sandbox_id=sandbox_id,
            provider=provider,
            source=source,
            sampled_at=sampled_at,
            cpu=cpu,
            memory=memory,
            disk=disk,
            oom_kills=oom_kills,
            samples=samples,
        )

        sandbox_metrics.additional_properties = d
        return sandbox_metrics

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
