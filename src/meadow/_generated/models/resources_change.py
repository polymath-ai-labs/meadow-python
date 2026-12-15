from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.resources_change_size import ResourcesChangeSize
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourcesChange")


@_attrs_define
class ResourcesChange:
    """A new size for a machine. Send at least one field; a field left out keeps the
    machine's value. The units are those of `Resources`. A GPU cannot change.

        Attributes:
            size (ResourcesChangeSize | Unset): A shorthand size preset that sets both `cpu` and `memory_mb` at 2 GiB per
                CPU
                without changing `disk_mb`: `xs` (1 CPU, 2048 MB), `s` (2 CPU, 4096 MB), `m`
                (4 CPU, 8192 MB), `l` (8 CPU, 16384 MB), `xl` (16 CPU, 32768 MB), and `xxl`
                (32 CPU, 65536 MB). You may override either `cpu` or `memory_mb` alongside
                `size`, but sending both `cpu` and `memory_mb` with `size` returns 400.
            cpu (float | Unset): The new CPU limit, above 0.
            memory_mb (int | Unset): The new memory limit in MB.
            disk_mb (int | Unset): The new disk in MB.
    """

    size: ResourcesChangeSize | Unset = UNSET
    cpu: float | Unset = UNSET
    memory_mb: int | Unset = UNSET
    disk_mb: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        size: str | Unset = UNSET
        if not isinstance(self.size, Unset):
            size = self.size.value

        cpu = self.cpu

        memory_mb = self.memory_mb

        disk_mb = self.disk_mb

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if size is not UNSET:
            field_dict["size"] = size
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if disk_mb is not UNSET:
            field_dict["disk_mb"] = disk_mb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _size = d.pop("size", UNSET)
        size: ResourcesChangeSize | Unset
        if isinstance(_size, Unset):
            size = UNSET
        else:
            size = ResourcesChangeSize(_size)

        cpu = d.pop("cpu", UNSET)

        memory_mb = d.pop("memory_mb", UNSET)

        disk_mb = d.pop("disk_mb", UNSET)

        resources_change = cls(
            size=size,
            cpu=cpu,
            memory_mb=memory_mb,
            disk_mb=disk_mb,
        )

        return resources_change
