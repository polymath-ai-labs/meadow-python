from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineSidecarHold")


@_attrs_define
class MachineSidecarHold:
    """The size Meadow holds spend for, for one sidecar, at Modal's list rate on top of
    the main container, for the machine's whole lifetime, until a Modal bill shows
    how Modal charges sidecars. Modal takes no CPU or memory request for a sidecar,
    so this is no limit, except on the `vm` runtime, where `memory_mb` is what the
    sidecar takes from the machine's own `memory_mb`.

        Attributes:
            cpu (float | Unset): CPU cores held.
            memory_mb (int | Unset): Memory held, in MB.
    """

    cpu: float | Unset = UNSET
    memory_mb: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        cpu = self.cpu

        memory_mb = self.memory_mb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cpu = d.pop("cpu", UNSET)

        memory_mb = d.pop("memory_mb", UNSET)

        machine_sidecar_hold = cls(
            cpu=cpu,
            memory_mb=memory_mb,
        )

        machine_sidecar_hold.additional_properties = d
        return machine_sidecar_hold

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
