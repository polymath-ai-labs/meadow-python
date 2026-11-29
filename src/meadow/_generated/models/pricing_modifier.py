from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingModifier")


@_attrs_define
class PricingModifier:
    """A multiplier on every token price when a call sets `field` to `value`.

    Attributes:
        provider (str):  Example: anthropic.
        field (str):  Example: inference_geo.
        value (str):  Example: us.
        multiplier (str):  Example: 1.1.
        source (str):
        checked (datetime.date):
        confirmed (bool):
    """

    provider: str
    field: str
    value: str
    multiplier: str
    source: str
    checked: datetime.date
    confirmed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        field = self.field

        value = self.value

        multiplier = self.multiplier

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "field": field,
                "value": value,
                "multiplier": multiplier,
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

        field = d.pop("field")

        value = d.pop("value")

        multiplier = d.pop("multiplier")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        pricing_modifier = cls(
            provider=provider,
            field=field,
            value=value,
            multiplier=multiplier,
            source=source,
            checked=checked,
            confirmed=confirmed,
        )

        pricing_modifier.additional_properties = d
        return pricing_modifier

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
