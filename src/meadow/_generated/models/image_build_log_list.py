from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_build_log_list_object import ImageBuildLogListObject

if TYPE_CHECKING:
    from ..models.image_build_log_entry import ImageBuildLogEntry


T = TypeVar("T", bound="ImageBuildLogList")


@_attrs_define
class ImageBuildLogList:
    """The provider's build log for one build of an image, oldest first.

    Attributes:
        object_ (ImageBuildLogListObject):
        image_id (str): The image id.
        provider (str): The provider whose build log this is.
        data (list[ImageBuildLogEntry]):
        truncated (bool): True when Meadow dropped lines past the line or byte cap.
    """

    object_: ImageBuildLogListObject
    image_id: str
    provider: str
    data: list[ImageBuildLogEntry]
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        image_id = self.image_id

        provider = self.provider

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "image_id": image_id,
                "provider": provider,
                "data": data,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_build_log_entry import ImageBuildLogEntry  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ImageBuildLogListObject(d.pop("object"))

        image_id = d.pop("image_id")

        provider = d.pop("provider")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ImageBuildLogEntry.from_dict(data_item_data)

            data.append(data_item)

        truncated = d.pop("truncated")

        image_build_log_list = cls(
            object_=object_,
            image_id=image_id,
            provider=provider,
            data=data,
            truncated=truncated,
        )

        image_build_log_list.additional_properties = d
        return image_build_log_list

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
