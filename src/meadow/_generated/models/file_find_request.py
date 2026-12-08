from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileFindRequest")


@_attrs_define
class FileFindRequest:
    """
    Attributes:
        path (str): Absolute directory or file path to search.
        query (str): Text to search for.
        case_sensitive (bool | Unset):  Default: False.
        file_pattern (str | Unset): Filename glob filter, such as `*.go`.
        exclude_dirs (list[str] | Unset): Directory basenames to skip recursively.
        context_lines (int | Unset): Lines of context when the provider supports them. Default: 0.
        limit (int | Unset):  Default: 100.
    """

    path: str
    query: str
    case_sensitive: bool | Unset = False
    file_pattern: str | Unset = UNSET
    exclude_dirs: list[str] | Unset = UNSET
    context_lines: int | Unset = 0
    limit: int | Unset = 100
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        query = self.query

        case_sensitive = self.case_sensitive

        file_pattern = self.file_pattern

        exclude_dirs: list[str] | Unset = UNSET
        if not isinstance(self.exclude_dirs, Unset):
            exclude_dirs = self.exclude_dirs

        context_lines = self.context_lines

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
                "query": query,
            }
        )
        if case_sensitive is not UNSET:
            field_dict["case_sensitive"] = case_sensitive
        if file_pattern is not UNSET:
            field_dict["file_pattern"] = file_pattern
        if exclude_dirs is not UNSET:
            field_dict["exclude_dirs"] = exclude_dirs
        if context_lines is not UNSET:
            field_dict["context_lines"] = context_lines
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        query = d.pop("query")

        case_sensitive = d.pop("case_sensitive", UNSET)

        file_pattern = d.pop("file_pattern", UNSET)

        exclude_dirs = cast(list[str], d.pop("exclude_dirs", UNSET))

        context_lines = d.pop("context_lines", UNSET)

        limit = d.pop("limit", UNSET)

        file_find_request = cls(
            path=path,
            query=query,
            case_sensitive=case_sensitive,
            file_pattern=file_pattern,
            exclude_dirs=exclude_dirs,
            context_lines=context_lines,
            limit=limit,
        )

        file_find_request.additional_properties = d
        return file_find_request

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
