from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.file_search_result_object import FileSearchResultObject

if TYPE_CHECKING:
    from ..models.file_search_match import FileSearchMatch


T = TypeVar("T", bound="FileSearchResult")


@_attrs_define
class FileSearchResult:
    """
    Attributes:
        object_ (FileSearchResultObject):
        data (list[FileSearchMatch]):
        has_more (bool):
    """

    object_: FileSearchResultObject
    data: list[FileSearchMatch]
    has_more: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "data": data,
                "has_more": has_more,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_search_match import FileSearchMatch  # noqa: PLC0415

        d = dict(src_dict)
        object_ = FileSearchResultObject(d.pop("object"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = FileSearchMatch.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        file_search_result = cls(
            object_=object_,
            data=data,
            has_more=has_more,
        )

        file_search_result.additional_properties = d
        return file_search_result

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
