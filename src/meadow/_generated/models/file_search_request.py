from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileSearchRequest")


@_attrs_define
class FileSearchRequest:
    """
    Attributes:
        path (str): Absolute root directory to search under.
        pattern (str | Unset): Filename glob pattern, or fuzzy subsequence query when `fuzzy` is true.
        type_ (str | Unset): Restrict matches to `file` or `directory`.
        exclude_dirs (list[str] | Unset): Directory basenames to skip recursively.
        exclude_hidden (bool | Unset): Skip dot-prefixed entries. Default: False.
        fuzzy (bool | Unset): Rank paths by fuzzy subsequence match against `pattern`. Default: False.
        limit (int | Unset): Maximum matches to return. Default: 100.
    """

    path: str
    pattern: str | Unset = UNSET
    type_: str | Unset = UNSET
    exclude_dirs: list[str] | Unset = UNSET
    exclude_hidden: bool | Unset = False
    fuzzy: bool | Unset = False
    limit: int | Unset = 100
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        pattern = self.pattern

        type_ = self.type_

        exclude_dirs: list[str] | Unset = UNSET
        if not isinstance(self.exclude_dirs, Unset):
            exclude_dirs = self.exclude_dirs

        exclude_hidden = self.exclude_hidden

        fuzzy = self.fuzzy

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
            }
        )
        if pattern is not UNSET:
            field_dict["pattern"] = pattern
        if type_ is not UNSET:
            field_dict["type"] = type_
        if exclude_dirs is not UNSET:
            field_dict["exclude_dirs"] = exclude_dirs
        if exclude_hidden is not UNSET:
            field_dict["exclude_hidden"] = exclude_hidden
        if fuzzy is not UNSET:
            field_dict["fuzzy"] = fuzzy
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        pattern = d.pop("pattern", UNSET)

        type_ = d.pop("type", UNSET)

        exclude_dirs = cast(list[str], d.pop("exclude_dirs", UNSET))

        exclude_hidden = d.pop("exclude_hidden", UNSET)

        fuzzy = d.pop("fuzzy", UNSET)

        limit = d.pop("limit", UNSET)

        file_search_request = cls(
            path=path,
            pattern=pattern,
            type_=type_,
            exclude_dirs=exclude_dirs,
            exclude_hidden=exclude_hidden,
            fuzzy=fuzzy,
            limit=limit,
        )

        file_search_request.additional_properties = d
        return file_search_request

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
