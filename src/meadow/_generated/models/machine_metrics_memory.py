from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineMetricsMemory")


@_attrs_define
class MachineMetricsMemory:
    """
    Attributes:
        used_bytes (int | None): Memory in use, without the page cache the kernel can drop.
        total_bytes (int | None): The machine's memory limit.
        cache_bytes (int | None | Unset): Page cache bytes reported by the provider, when available behind `sandbox-
            metrics-extended`.
    """

    used_bytes: int | None
    total_bytes: int | None
    cache_bytes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        used_bytes: int | None
        used_bytes = self.used_bytes

        total_bytes: int | None
        total_bytes = self.total_bytes

        cache_bytes: int | None | Unset
        if isinstance(self.cache_bytes, Unset):
            cache_bytes = UNSET
        else:
            cache_bytes = self.cache_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "used_bytes": used_bytes,
                "total_bytes": total_bytes,
            }
        )
        if cache_bytes is not UNSET:
            field_dict["cache_bytes"] = cache_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_used_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        used_bytes = _parse_used_bytes(d.pop("used_bytes"))

        def _parse_total_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        total_bytes = _parse_total_bytes(d.pop("total_bytes"))

        def _parse_cache_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cache_bytes = _parse_cache_bytes(d.pop("cache_bytes", UNSET))

        machine_metrics_memory = cls(
            used_bytes=used_bytes,
            total_bytes=total_bytes,
            cache_bytes=cache_bytes,
        )

        machine_metrics_memory.additional_properties = d
        return machine_metrics_memory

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
