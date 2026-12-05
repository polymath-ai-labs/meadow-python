from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileContentMatch")


@_attrs_define
class FileContentMatch:
    """
    Attributes:
        path (str):
        line (int):
        text (str): The matched line, cut to its first 1024 bytes on every provider.
        column (int | Unset):
        context (str | Unset):
    """

    path: str
    line: int
    text: str
    column: int | Unset = UNSET
    context: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        line = self.line

        text = self.text

        column = self.column

        context = self.context

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
                "line": line,
                "text": text,
            }
        )
        if column is not UNSET:
            field_dict["column"] = column
        if context is not UNSET:
            field_dict["context"] = context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        line = d.pop("line")

        text = d.pop("text")

        column = d.pop("column", UNSET)

        context = d.pop("context", UNSET)

        file_content_match = cls(
            path=path,
            line=line,
            text=text,
            column=column,
            context=context,
        )

        file_content_match.additional_properties = d
        return file_content_match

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
