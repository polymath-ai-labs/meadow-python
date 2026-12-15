from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.resources_size import ResourcesSize
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resources_gpu import ResourcesGpu


T = TypeVar("T", bound="Resources")


@_attrs_define
class Resources:
    """The size of the machine. Unknown fields return 400.

    Attributes:
        size (ResourcesSize | Unset): A shorthand size preset that expands to `cpu` and `memory_mb` at 2 GiB per CPU
            with `disk_mb` left unset: `xs` (1 CPU, 2048 MB), `s` (2 CPU, 4096 MB, the
            default), `m` (4 CPU, 8192 MB), `l` (8 CPU, 16384 MB), `xl` (16 CPU, 32768 MB),
            and `xxl` (32 CPU, 65536 MB). You may override either `cpu` or `memory_mb`
            alongside `size` (and pass `disk_mb` or `gpu`), but sending both `cpu` and
            `memory_mb` with `size` returns 400. Input-only: responses return canonical
            `cpu`, `memory_mb`, `disk_mb` and `gpu`.
        cpu (float | Unset): The most CPU the machine can use. Must be above 0. The unit differs by provider
            and Meadow does not convert it: Daytona counts virtual CPUs and rounds up to
            a whole number. Modal counts physical cores, which it documents as two
            virtual CPUs each, and takes fractions. Modal also reserves this amount. Size
            `cpu` for the provider that will serve. With
            `provider.options.modal.burst: true` it is only a floor on Modal.
             Default: 2.0.
        memory_mb (int | Unset): The most memory the machine can use, in MB, at least 1. Daytona rounds up to
            a whole GiB. A command that passes the limit is killed on Daytona. On Modal
            the whole machine ends and reads `failed` with `provider_lost`. With
            `provider.options.modal.burst: true` it is only a floor on Modal.
             Default: 4096.
        disk_mb (int | Unset): Disk in MB, at least 1. Daytona rounds up to a whole GiB and gives 3 GiB
            when this is left out. Modal has no disk setting: every machine gets 512
            GiB, and a request above that skips Modal with an `unsupported` attempt.
        gpu (ResourcesGpu | Unset): Ask for GPUs. Left out, the machine has none.
    """

    size: ResourcesSize | Unset = UNSET
    cpu: float | Unset = 2.0
    memory_mb: int | Unset = 4096
    disk_mb: int | Unset = UNSET
    gpu: ResourcesGpu | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        size: str | Unset = UNSET
        if not isinstance(self.size, Unset):
            size = self.size.value

        cpu = self.cpu

        memory_mb = self.memory_mb

        disk_mb = self.disk_mb

        gpu: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gpu, Unset):
            gpu = self.gpu.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if size is not UNSET:
            field_dict["size"] = size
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
        _size = d.pop("size", UNSET)
        size: ResourcesSize | Unset
        if isinstance(_size, Unset):
            size = UNSET
        else:
            size = ResourcesSize(_size)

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
            size=size,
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
