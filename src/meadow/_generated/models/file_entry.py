from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.file_entry_object import FileEntryObject
from ..models.file_entry_type import FileEntryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.file_entry_metadata import FileEntryMetadata


T = TypeVar("T", bound="FileEntry")


@_attrs_define
class FileEntry:
    """One path in a sandbox, as `stat` reports it without following a link. A name
    holds whatever bytes the sandbox stored. JSON carries only UTF-8, so when a
    string field holds bytes that are not UTF-8, each run of such bytes is shown as U+FFFD
    and the field's `_base64` twin holds the exact bytes, in standard base64. The
    twin is left out otherwise.

        Attributes:
            object_ (FileEntryObject): Always `file_entry`.
            name (str): The last part of `path`. For `/` it is `/`.
            path (str): The absolute path in the sandbox.
            type_ (FileEntryType): - `file`: a regular file.
                - `directory`: a directory.
                - `symlink`: a symbolic link, whatever it points to. It was not followed.
                - `other`: a device, socket or named pipe.
            size (int): Size in bytes, as `stat` reports it. For a link, the length of its target.
            mode (str): Permission bits in octal, four digits, such as `0644` or `4755`.
            modified_at (datetime.datetime): When the content last changed, to the second.
            link_target (None | str): What a symbolic link points to, as stored. It may be relative, and it may not exist.
                Null for every other type.
            name_base64 (str | Unset): The exact bytes of `name`. Only when `name` is not UTF-8.
            path_base64 (str | Unset): The exact bytes of `path`. Only when `path` is not UTF-8.
            link_target_base64 (str | Unset): The exact bytes of `link_target`. Only when it is not UTF-8.
            metadata (FileEntryMetadata | Unset): Custom file extended-attribute metadata (E2B envd >= 0.6.2, behind the
                `sandbox-file-metadata` feature flag). Omitted when empty.
    """

    object_: FileEntryObject
    name: str
    path: str
    type_: FileEntryType
    size: int
    mode: str
    modified_at: datetime.datetime
    link_target: None | str
    name_base64: str | Unset = UNSET
    path_base64: str | Unset = UNSET
    link_target_base64: str | Unset = UNSET
    metadata: FileEntryMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        name = self.name

        path = self.path

        type_ = self.type_.value

        size = self.size

        mode = self.mode

        modified_at = self.modified_at.isoformat()

        link_target: None | str
        link_target = self.link_target

        name_base64 = self.name_base64

        path_base64 = self.path_base64

        link_target_base64 = self.link_target_base64

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "name": name,
                "path": path,
                "type": type_,
                "size": size,
                "mode": mode,
                "modified_at": modified_at,
                "link_target": link_target,
            }
        )
        if name_base64 is not UNSET:
            field_dict["name_base64"] = name_base64
        if path_base64 is not UNSET:
            field_dict["path_base64"] = path_base64
        if link_target_base64 is not UNSET:
            field_dict["link_target_base64"] = link_target_base64
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_entry_metadata import FileEntryMetadata  # noqa: PLC0415

        d = dict(src_dict)
        object_ = FileEntryObject(d.pop("object"))

        name = d.pop("name")

        path = d.pop("path")

        type_ = FileEntryType(d.pop("type"))

        size = d.pop("size")

        mode = d.pop("mode")

        modified_at = datetime.datetime.fromisoformat(d.pop("modified_at"))

        def _parse_link_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        link_target = _parse_link_target(d.pop("link_target"))

        name_base64 = d.pop("name_base64", UNSET)

        path_base64 = d.pop("path_base64", UNSET)

        link_target_base64 = d.pop("link_target_base64", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: FileEntryMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = FileEntryMetadata.from_dict(_metadata)

        file_entry = cls(
            object_=object_,
            name=name,
            path=path,
            type_=type_,
            size=size,
            mode=mode,
            modified_at=modified_at,
            link_target=link_target,
            name_base64=name_base64,
            path_base64=path_base64,
            link_target_base64=link_target_base64,
            metadata=metadata,
        )

        file_entry.additional_properties = d
        return file_entry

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
