from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingImagePricesItem")


@_attrs_define
class PricingImagePricesItem:
    """
    Attributes:
        per_image (str): US dollars per image. Example: 0.005.
        quality (str | Unset): Left out on a model that takes no quality. Example: low.
        size (str | Unset): Left out on a model that takes no size. Example: 000007ab5.
    """

    per_image: str
    quality: str | Unset = UNSET
    size: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        per_image = self.per_image

        quality = self.quality

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "per_image": per_image,
            }
        )
        if quality is not UNSET:
            field_dict["quality"] = quality
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        per_image = d.pop("per_image")

        quality = d.pop("quality", UNSET)

        size = d.pop("size", UNSET)

        pricing_image_prices_item = cls(
            per_image=per_image,
            quality=quality,
            size=size,
        )

        pricing_image_prices_item.additional_properties = d
        return pricing_image_prices_item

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
