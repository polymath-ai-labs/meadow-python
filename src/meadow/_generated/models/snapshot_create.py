from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SnapshotCreate")


@_attrs_define
class SnapshotCreate:
    """The body of `POST /v1/sandboxes/{sandbox_id}/snapshot`. Every field is optional. Unknown fields return 400.

    Attributes:
        memory (bool | Unset): Also save memory and processes. Needs the `memory_snapshot` capability. Default: False.
        path (str | Unset): Save one folder of the sandbox in place of the whole sandbox: a directory
            snapshot. An absolute path, not `/`, with no `.` or `..` part, and not under
            `/proc`, `/sys`, `/dev`, `/boot`, `/etc`, `/bin`, `/sbin`, `/lib` or `/lib64`.
            Only Modal takes one; other providers return 400 `unsupported`. Not with
            `memory: true`. A directory snapshot cannot be a create's `snapshot_id`: mount it
            into a new sandbox with `snapshot_mounts`. Behind the feature flag
            `modal-directory-snapshots`, off by default: while it is off, a request that
            sends `path` gets 403 `feature_disabled`.
        end_sandbox (bool | Unset): Allow the snapshot to end the source sandbox. Modal ends the source when it
            takes a memory snapshot, so a memory snapshot on Modal needs this set to true.
            Vercel stops the source on every snapshot, so a snapshot on Vercel needs it too.
            Without it the call returns 400 with code `unsupported`.
             Default: False.
        name (str | Unset): A label for people. It need not be unique.
        ttl_seconds (int | Unset): How long to keep the snapshot, in seconds, up to 365 days. Left out, a files-only
            snapshot is
            kept 30 days. A memory snapshot on Modal is kept 7 days and cannot be kept
            longer, so a larger value returns 400.
    """

    memory: bool | Unset = False
    path: str | Unset = UNSET
    end_sandbox: bool | Unset = False
    name: str | Unset = UNSET
    ttl_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        memory = self.memory

        path = self.path

        end_sandbox = self.end_sandbox

        name = self.name

        ttl_seconds = self.ttl_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if memory is not UNSET:
            field_dict["memory"] = memory
        if path is not UNSET:
            field_dict["path"] = path
        if end_sandbox is not UNSET:
            field_dict["end_sandbox"] = end_sandbox
        if name is not UNSET:
            field_dict["name"] = name
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        memory = d.pop("memory", UNSET)

        path = d.pop("path", UNSET)

        end_sandbox = d.pop("end_sandbox", UNSET)

        name = d.pop("name", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        snapshot_create = cls(
            memory=memory,
            path=path,
            end_sandbox=end_sandbox,
            name=name,
            ttl_seconds=ttl_seconds,
        )

        snapshot_create.additional_properties = d
        return snapshot_create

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
