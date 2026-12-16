from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BYOCHardware")


@_attrs_define
class BYOCHardware:
    """Hardware reported at attachment before the owner's routing limits.

    Attributes:
        os (str):
        arch (str):
        cpu (int):
        memory_mb (int):
        disk_mb (int):
        gpu_sku (str):
        gpu_count (int):
        gpu_vram_gb (int):
    """

    os: str
    arch: str
    cpu: int
    memory_mb: int
    disk_mb: int
    gpu_sku: str
    gpu_count: int
    gpu_vram_gb: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        os = self.os

        arch = self.arch

        cpu = self.cpu

        memory_mb = self.memory_mb

        disk_mb = self.disk_mb

        gpu_sku = self.gpu_sku

        gpu_count = self.gpu_count

        gpu_vram_gb = self.gpu_vram_gb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "os": os,
                "arch": arch,
                "cpu": cpu,
                "memory_mb": memory_mb,
                "disk_mb": disk_mb,
                "gpu_sku": gpu_sku,
                "gpu_count": gpu_count,
                "gpu_vram_gb": gpu_vram_gb,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        os = d.pop("os")

        arch = d.pop("arch")

        cpu = d.pop("cpu")

        memory_mb = d.pop("memory_mb")

        disk_mb = d.pop("disk_mb")

        gpu_sku = d.pop("gpu_sku")

        gpu_count = d.pop("gpu_count")

        gpu_vram_gb = d.pop("gpu_vram_gb")

        byoc_hardware = cls(
            os=os,
            arch=arch,
            cpu=cpu,
            memory_mb=memory_mb,
            disk_mb=disk_mb,
            gpu_sku=gpu_sku,
            gpu_count=gpu_count,
            gpu_vram_gb=gpu_vram_gb,
        )

        byoc_hardware.additional_properties = d
        return byoc_hardware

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
