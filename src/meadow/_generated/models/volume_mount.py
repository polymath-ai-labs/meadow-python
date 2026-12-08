from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VolumeMount")


@_attrs_define
class VolumeMount:
    """
    Attributes:
        id (str): A volume `id` from `POST /v1/volumes`.
        path (str): Where the volume appears in the machine. An absolute path, not `/`, with no
            `.` or `..` part, and not under `/proc`, `/sys`, `/dev`, `/boot`, `/etc`,
            `/bin`, `/sbin`, `/lib` or `/lib64`. Each path once per create.
        read_only (bool | Unset): Mount the volume read-only. Default: False.
        subpath (str | Unset): Mount one folder of the volume in place of the whole volume, such as
            `users/alice`. The machine sees only that folder at `path` and cannot reach the
            rest of the volume. A relative path: no leading or trailing `/`, no `//`, no
            `.` or `..` part, and only letters, digits, `.`, `_` and `-` in each part. A
            folder that does not exist yet starts empty. Daytona and Modal mount a subpath;
            a create with one leaves out every other provider with reason
            `missing_capability`. Behind the feature flag `volume-subpath`, off by default:
            while it is off, a create or route dry run that sends `subpath` gets 403
            `feature_disabled`. Left out of a machine's `volumes` when the mount had none.
    """

    id: str
    path: str
    read_only: bool | Unset = False
    subpath: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        path = self.path

        read_only = self.read_only

        subpath = self.subpath

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "path": path,
            }
        )
        if read_only is not UNSET:
            field_dict["read_only"] = read_only
        if subpath is not UNSET:
            field_dict["subpath"] = subpath

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        path = d.pop("path")

        read_only = d.pop("read_only", UNSET)

        subpath = d.pop("subpath", UNSET)

        volume_mount = cls(
            id=id,
            path=path,
            read_only=read_only,
            subpath=subpath,
        )

        volume_mount.additional_properties = d
        return volume_mount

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
