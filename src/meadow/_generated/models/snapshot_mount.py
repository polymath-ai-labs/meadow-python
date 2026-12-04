from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SnapshotMount")


@_attrs_define
class SnapshotMount:
    """
    Attributes:
        snapshot_id (str): A directory snapshot, one taken with `path`.
        path (str): Where the snapshot's files appear in the sandbox. An absolute path, not `/`,
            with no `.` or `..` part, and not under `/proc`, `/sys`, `/dev`, `/boot`,
            `/etc`, `/bin`, `/sbin`, `/lib` or `/lib64`. No two mounts, and no mount and a
            volume, may share a path or sit one inside the other. The sandbox can write to
            the mounted files; writes stay in that sandbox.
    """

    snapshot_id: str
    path: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        snapshot_id = self.snapshot_id

        path = self.path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "snapshot_id": snapshot_id,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        snapshot_id = d.pop("snapshot_id")

        path = d.pop("path")

        snapshot_mount = cls(
            snapshot_id=snapshot_id,
            path=path,
        )

        snapshot_mount.additional_properties = d
        return snapshot_mount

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
