from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingCacheStorage")


@_attrs_define
class PricingCacheStorage:
    """The storage price of an explicit context cache of one model at one provider.

    Attributes:
        provider (str):  Example: google.
        model (str):  Example: gemini-4-carbon.
        per_million_tokens_hour (str): US dollars for each million cached tokens for each hour. Example: 4.50.
        source (str): The provider page that was read.
        checked (datetime.date):  Example: 2026-12-04.
        confirmed (bool): True once a call was compared with the provider's bill.
    """

    provider: str
    model: str
    per_million_tokens_hour: str
    source: str
    checked: datetime.date
    confirmed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        per_million_tokens_hour = self.per_million_tokens_hour

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "per_million_tokens_hour": per_million_tokens_hour,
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

        model = d.pop("model")

        per_million_tokens_hour = d.pop("per_million_tokens_hour")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        pricing_cache_storage = cls(
            provider=provider,
            model=model,
            per_million_tokens_hour=per_million_tokens_hour,
            source=source,
            checked=checked,
            confirmed=confirmed,
        )

        pricing_cache_storage.additional_properties = d
        return pricing_cache_storage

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
