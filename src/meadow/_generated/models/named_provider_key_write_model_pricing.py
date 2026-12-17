from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.custom_model_price import CustomModelPrice


T = TypeVar("T", bound="NamedProviderKeyWriteModelPricing")


@_attrs_define
class NamedProviderKeyWriteModelPricing:
    """Optional declared per-alias token pricing for `custom` keys only. Map each
    configured alias (or `"*"` for an endpoint default) to its USD per million
    token rates. Omitting this field or sending `null` leaves pricing unset, so
    calls under a dollar limit or hard budget fail closed with 403
    `key_spend_price_unknown`. On a replace, omitting `model_pricing` clears
    any earlier declared pricing.

    """

    additional_properties: dict[str, CustomModelPrice] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_model_price import CustomModelPrice  # noqa: PLC0415

        d = dict(src_dict)
        named_provider_key_write_model_pricing = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = CustomModelPrice.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        named_provider_key_write_model_pricing.additional_properties = additional_properties
        return named_provider_key_write_model_pricing

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> CustomModelPrice:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: CustomModelPrice) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
