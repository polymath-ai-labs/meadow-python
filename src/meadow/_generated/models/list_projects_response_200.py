from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_projects_response_200_object import ListProjectsResponse200Object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project import Project


T = TypeVar("T", bound="ListProjectsResponse200")


@_attrs_define
class ListProjectsResponse200:
    """
    Attributes:
        object_ (ListProjectsResponse200Object | Unset): Always `list`, as on OpenAI and Stripe.
        has_more (bool | Unset): Always false. This list is not paged.
        data (list[Project] | Unset): Every project of the account, oldest first.
    """

    object_: ListProjectsResponse200Object | Unset = UNSET
    has_more: bool | Unset = UNSET
    data: list[Project] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_: str | Unset = UNSET
        if not isinstance(self.object_, Unset):
            object_ = self.object_.value

        has_more = self.has_more

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if object_ is not UNSET:
            field_dict["object"] = object_
        if has_more is not UNSET:
            field_dict["has_more"] = has_more
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project import Project  # noqa: PLC0415

        d = dict(src_dict)
        _object_ = d.pop("object", UNSET)
        object_: ListProjectsResponse200Object | Unset
        if isinstance(_object_, Unset):
            object_ = UNSET
        else:
            object_ = ListProjectsResponse200Object(_object_)

        has_more = d.pop("has_more", UNSET)

        _data = d.pop("data", UNSET)
        data: list[Project] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = Project.from_dict(data_item_data)

                data.append(data_item)

        list_projects_response_200 = cls(
            object_=object_,
            has_more=has_more,
            data=data,
        )

        list_projects_response_200.additional_properties = d
        return list_projects_response_200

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
