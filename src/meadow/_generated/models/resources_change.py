from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourcesChange")


@_attrs_define
class ResourcesChange:
    """A new size for a machine. Send at least one field; a field left out keeps the
    machine's value. The units are those of `Resources`. A GPU cannot change.

        Attributes:
            cpu (float | Unset): The new CPU limit, above 0.
            memory_mb (int | Unset): The new memory limit in MB.
            disk_mb (int | Unset): The new disk in MB.
    """

    cpu: float | Unset = UNSET
    memory_mb: int | Unset = UNSET
    disk_mb: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cpu = self.cpu

        memory_mb = self.memory_mb

        disk_mb = self.disk_mb

        field_dict: dict[str, Any] = {}

        field_dict.update({})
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
        cpu = d.pop("cpu", UNSET)

        memory_mb = d.pop("memory_mb", UNSET)

        disk_mb = d.pop("disk_mb", UNSET)

        resources_change = cls(
            cpu=cpu,
            memory_mb=memory_mb,
            disk_mb=disk_mb,
        )

        return resources_change
