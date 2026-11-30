from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_member_list_object import ProjectMemberListObject

if TYPE_CHECKING:
    from ..models.project_member import ProjectMember


T = TypeVar("T", bound="ProjectMemberList")


@_attrs_define
class ProjectMemberList:
    """
    Attributes:
        object_ (ProjectMemberListObject):
        data (list[ProjectMember]):
    """

    object_: ProjectMemberListObject
    data: list[ProjectMember]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_member import ProjectMember  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ProjectMemberListObject(d.pop("object"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ProjectMember.from_dict(data_item_data)

            data.append(data_item)

        project_member_list = cls(
            object_=object_,
            data=data,
        )

        project_member_list.additional_properties = d
        return project_member_list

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
