from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingUnpricedProvider")


@_attrs_define
class PricingUnpricedProvider:
    """
    Attributes:
        provider (str):  Example: deepseek.
        reason (str): The `cost_reason` every call through this provider gets. Example: time_of_day_price.
        source (str): The provider page that was read. Example: https://api-docs.deepseek.com/quick_start/pricing.
        checked (datetime.date):  Example: 2026-11-28.
    """

    provider: str
    reason: str
    source: str
    checked: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        reason = self.reason

        source = self.source

        checked = self.checked.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "reason": reason,
                "source": source,
                "checked": checked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        reason = d.pop("reason")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        pricing_unpriced_provider = cls(
            provider=provider,
            reason=reason,
            source=source,
            checked=checked,
        )

        pricing_unpriced_provider.additional_properties = d
        return pricing_unpriced_provider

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
