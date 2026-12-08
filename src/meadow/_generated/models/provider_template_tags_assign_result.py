from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_template_tags_assign_result_object import ProviderTemplateTagsAssignResultObject

T = TypeVar("T", bound="ProviderTemplateTagsAssignResult")


@_attrs_define
class ProviderTemplateTagsAssignResult:
    """
    Attributes:
        object_ (ProviderTemplateTagsAssignResultObject):
        provider (str):
        build_id (str):
        tags (list[str]):
    """

    object_: ProviderTemplateTagsAssignResultObject
    provider: str
    build_id: str
    tags: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        provider = self.provider

        build_id = self.build_id

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "provider": provider,
                "build_id": build_id,
                "tags": tags,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = ProviderTemplateTagsAssignResultObject(d.pop("object"))

        provider = d.pop("provider")

        build_id = d.pop("build_id")

        tags = cast(list[str], d.pop("tags"))

        provider_template_tags_assign_result = cls(
            object_=object_,
            provider=provider,
            build_id=build_id,
            tags=tags,
        )

        provider_template_tags_assign_result.additional_properties = d
        return provider_template_tags_assign_result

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
