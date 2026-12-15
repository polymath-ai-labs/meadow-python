from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_resource_pressure_level import MachineResourcePressureLevel

T = TypeVar("T", bound="MachineResourcePressure")


@_attrs_define
class MachineResourcePressure:
    """Read-only advisory memory and disk pressure evaluation for a running machine (behind `machine-resource-pressure-
    advisory`). Never triggers automatic shutdowns, resizes, or outbound alerts.

        Attributes:
            level (MachineResourcePressureLevel): Overall advisory pressure level. `unknown` means memory and disk metrics
                were missing or unmeasurable.
            memory_pressure_pct (float | None): Effective memory use percentage after subtracting reclaimable page cache
                when reported. Null when memory metrics are absent or total memory is not positive.
            disk_pressure_pct (float | None): Root filesystem disk use percentage. Null when disk metrics are absent or
                total disk is not positive.
            reasons (list[str]): Machine-readable pressure reasons for warning or critical levels, such as
                `memory_pressure_warning` or `disk_pressure_critical`.
            advisory_only (bool): Always `true` in Phase 1. Confirms this status is read-only and takes no automatic action.
    """

    level: MachineResourcePressureLevel
    memory_pressure_pct: float | None
    disk_pressure_pct: float | None
    reasons: list[str]
    advisory_only: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        level = self.level.value

        memory_pressure_pct: float | None
        memory_pressure_pct = self.memory_pressure_pct

        disk_pressure_pct: float | None
        disk_pressure_pct = self.disk_pressure_pct

        reasons = self.reasons

        advisory_only = self.advisory_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "memory_pressure_pct": memory_pressure_pct,
                "disk_pressure_pct": disk_pressure_pct,
                "reasons": reasons,
                "advisory_only": advisory_only,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        level = MachineResourcePressureLevel(d.pop("level"))

        def _parse_memory_pressure_pct(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        memory_pressure_pct = _parse_memory_pressure_pct(d.pop("memory_pressure_pct"))

        def _parse_disk_pressure_pct(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        disk_pressure_pct = _parse_disk_pressure_pct(d.pop("disk_pressure_pct"))

        reasons = cast(list[str], d.pop("reasons"))

        advisory_only = d.pop("advisory_only")

        machine_resource_pressure = cls(
            level=level,
            memory_pressure_pct=memory_pressure_pct,
            disk_pressure_pct=disk_pressure_pct,
            reasons=reasons,
            advisory_only=advisory_only,
        )

        machine_resource_pressure.additional_properties = d
        return machine_resource_pressure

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
