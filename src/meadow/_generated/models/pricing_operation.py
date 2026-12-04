from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingOperation")


@_attrs_define
class PricingOperation:
    """The price of one provider operation. An empty `model` prices every model of the operation at that provider.

    Attributes:
        provider (str):  Example: xai.
        operation (str):  Example: video.
        model (str):
        unit (str): What one `price` buys, such as `per_second` or `per_image`. Example: per_second.
        price (str): US dollars per unit. Example: 0.75.
        source (str): The provider page that was read.
        checked (datetime.date):  Example: 2026-12-04.
        confirmed (bool): True once a call was compared with the provider's bill.
    """

    provider: str
    operation: str
    model: str
    unit: str
    price: str
    source: str
    checked: datetime.date
    confirmed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        operation = self.operation

        model = self.model

        unit = self.unit

        price = self.price

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "operation": operation,
                "model": model,
                "unit": unit,
                "price": price,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        operation = d.pop("operation")

        model = d.pop("model")

        unit = d.pop("unit")

        price = d.pop("price")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        pricing_operation = cls(
            provider=provider,
            operation=operation,
            model=model,
            unit=unit,
            price=price,
            source=source,
            checked=checked,
            confirmed=confirmed,
        )

        pricing_operation.additional_properties = d
        return pricing_operation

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
