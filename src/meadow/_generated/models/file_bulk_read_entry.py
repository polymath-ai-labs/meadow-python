from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileBulkReadEntry")


@_attrs_define
class FileBulkReadEntry:
    """
    Attributes:
        path (str):
        content (str | Unset): UTF-8 text when valid UTF-8 and no error occurred.
        content_base64 (str | Unset): Standard base64 file bytes when no error occurred.
        error (str | Unset):
    """

    path: str
    content: str | Unset = _attrs_field(default=UNSET, repr=False)
    content_base64: str | Unset = _attrs_field(default=UNSET, repr=False)
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        content = self.content

        content_base64 = self.content_base64

        error = self.error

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
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        content = d.pop("content", UNSET)

        content_base64 = d.pop("content_base64", UNSET)

        error = d.pop("error", UNSET)

        file_bulk_read_entry = cls(
            path=path,
            content=content,
            content_base64=content_base64,
            error=error,
        )

        file_bulk_read_entry.additional_properties = d
        return file_bulk_read_entry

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
