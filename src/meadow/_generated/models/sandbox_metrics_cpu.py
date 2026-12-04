from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SandboxMetricsCpu")


@_attrs_define
class SandboxMetricsCpu:
    """
    Attributes:
        count (float | None): The CPUs the sandbox may use: the cgroup quota where one is set, otherwise the CPUs the
            sandbox sees.
        used_percent (float | None): CPU use as a share of `count`, from 0 to 100. From the provider, or over one second
            for `guest`.
    """

    count: float | None
    used_percent: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        count: float | None
        count = self.count

        used_percent: float | None
        used_percent = self.used_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "used_percent": used_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        count = _parse_count(d.pop("count"))

        def _parse_used_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        used_percent = _parse_used_percent(d.pop("used_percent"))

        sandbox_metrics_cpu = cls(
            count=count,
            used_percent=used_percent,
        )

        sandbox_metrics_cpu.additional_properties = d
        return sandbox_metrics_cpu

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
