from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_template_tag_list_object import ProviderTemplateTagListObject

if TYPE_CHECKING:
    from ..models.provider_template_tag import ProviderTemplateTag


T = TypeVar("T", bound="ProviderTemplateTagList")


@_attrs_define
class ProviderTemplateTagList:
    """
    Attributes:
        object_ (ProviderTemplateTagListObject):
        provider (str):
        template (str):
        data (list[ProviderTemplateTag]):
    """

    object_: ProviderTemplateTagListObject
    provider: str
    template: str
    data: list[ProviderTemplateTag]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        provider = self.provider

        template = self.template

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "provider": provider,
                "template": template,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_template_tag import ProviderTemplateTag  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ProviderTemplateTagListObject(d.pop("object"))

        provider = d.pop("provider")

        template = d.pop("template")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ProviderTemplateTag.from_dict(data_item_data)

            data.append(data_item)

        provider_template_tag_list = cls(
            object_=object_,
            provider=provider,
            template=template,
            data=data,
        )

        provider_template_tag_list.additional_properties = d
        return provider_template_tag_list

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
