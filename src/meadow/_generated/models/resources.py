from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resources_gpu import ResourcesGpu


T = TypeVar("T", bound="Resources")


@_attrs_define
class Resources:
    """The size of the sandbox. Unknown fields return 400.

    Attributes:
        cpu (float | Unset): The most CPU the sandbox can use. Must be above 0. The unit differs by provider
            and Meadow does not convert it: Daytona counts virtual CPUs and rounds up to
            a whole number. Modal counts physical cores, which it documents as two
            virtual CPUs each, and takes fractions. Modal also reserves this amount. Size
            `cpu` for the provider that will serve. With
            `provider.options.modal.burst: true` it is only a floor on Modal.
             Default: 2.0.
        memory_mb (int | Unset): The most memory the sandbox can use, in MB, at least 1. Daytona rounds up to
            a whole GiB. A command that passes the limit is killed on Daytona. On Modal
            the whole sandbox ends and reads `failed` with `provider_lost`. With
            `provider.options.modal.burst: true` it is only a floor on Modal.
             Default: 4096.
        disk_mb (int | Unset): Disk in MB, at least 1. Daytona rounds up to a whole GiB and gives 3 GiB
            when this is left out. Modal has no disk setting: every sandbox gets 512
            GiB, and a request above that skips Modal with an `unsupported` attempt.
        gpu (ResourcesGpu | Unset): Ask for GPUs. Left out, the sandbox has none.
    """

    cpu: float | Unset = 2.0
    memory_mb: int | Unset = 4096
    disk_mb: int | Unset = UNSET
    gpu: ResourcesGpu | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        cpu = self.cpu

        memory_mb = self.memory_mb

        disk_mb = self.disk_mb

        gpu: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gpu, Unset):
            gpu = self.gpu.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if disk_mb is not UNSET:
            field_dict["disk_mb"] = disk_mb
        if gpu is not UNSET:
            field_dict["gpu"] = gpu

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resources_gpu import ResourcesGpu  # noqa: PLC0415

        d = dict(src_dict)
        cpu = d.pop("cpu", UNSET)

        memory_mb = d.pop("memory_mb", UNSET)

        disk_mb = d.pop("disk_mb", UNSET)

        _gpu = d.pop("gpu", UNSET)
        gpu: ResourcesGpu | Unset
        if isinstance(_gpu, Unset):
            gpu = UNSET
        else:
            gpu = ResourcesGpu.from_dict(_gpu)

        resources = cls(
            cpu=cpu,
            memory_mb=memory_mb,
            disk_mb=disk_mb,
            gpu=gpu,
        )

        resources.additional_properties = d
        return resources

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
