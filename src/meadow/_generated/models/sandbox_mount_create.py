from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxMountCreate")


@_attrs_define
class SandboxMountCreate:
    """The body of `POST /v1/sandboxes/{sandbox_id}/mounts`. Unknown fields return 400.

    Attributes:
        path (str): Where to mount. An absolute path, not `/`, with no `.` or `..` part, and not
            under `/proc`, `/sys`, `/dev`, `/boot`, `/etc`, `/bin`, `/sbin`, `/lib` or
            `/lib64`. It must not be, or overlap, a volume's path.
        snapshot_id (str | Unset): A ready directory snapshot of the key's project, on the sandbox's provider and
            provider key. Leave it out to mount an empty folder.
    """

    path: str
    snapshot_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        snapshot_id = self.snapshot_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
            }
        )
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        snapshot_id = d.pop("snapshot_id", UNSET)

        sandbox_mount_create = cls(
            path=path,
            snapshot_id=snapshot_id,
        )

        sandbox_mount_create.additional_properties = d
        return sandbox_mount_create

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
