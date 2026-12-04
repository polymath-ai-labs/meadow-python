from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.file_content_search_match_object import FileContentSearchMatchObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="FileContentSearchMatch")


@_attrs_define
class FileContentSearchMatch:
    """One file whose content holds the query.

    Attributes:
        object_ (FileContentSearchMatchObject):
        path (str): The absolute path. A byte that is not UTF-8 is sent as U+FFFD, and `path_base64` holds the exact
            bytes.
        path_base64 (str | Unset): The exact bytes of `path` in base64. Set only when `path` is not UTF-8.
    """

    object_: FileContentSearchMatchObject
    path: str
    path_base64: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        path = self.path

        path_base64 = self.path_base64

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "path": path,
            }
        )
        if path_base64 is not UNSET:
            field_dict["path_base64"] = path_base64

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = FileContentSearchMatchObject(d.pop("object"))

        path = d.pop("path")

        path_base64 = d.pop("path_base64", UNSET)

        file_content_search_match = cls(
            object_=object_,
            path=path,
            path_base64=path_base64,
        )

        file_content_search_match.additional_properties = d
        return file_content_search_match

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
