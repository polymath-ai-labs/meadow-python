from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileBulkWriteEntry")


@_attrs_define
class FileBulkWriteEntry:
    """
    Attributes:
        path (str):
        content (str | Unset): UTF-8 file text. Provide either `content` or `content_base64`.
        content_base64 (str | Unset): Standard base64 file bytes. Provide either `content` or `content_base64`.
    """

    path: str
    content: str | Unset = _attrs_field(default=UNSET, repr=False)
    content_base64: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        content = self.content

        content_base64 = self.content_base64

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
            }
        )
        if content is not UNSET:
            field_dict["content"] = content
        if content_base64 is not UNSET:
            field_dict["content_base64"] = content_base64

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        content = d.pop("content", UNSET)

        content_base64 = d.pop("content_base64", UNSET)

        file_bulk_write_entry = cls(
            path=path,
            content=content,
            content_base64=content_base64,
        )

        file_bulk_write_entry.additional_properties = d
        return file_bulk_write_entry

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
