from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingTranscription")


@_attrs_define
class PricingTranscription:
    """The per-minute price of one speech to text model. A call under a dollar limit holds the duration its file's headers
    give, at this price, before the call.

        Attributes:
            provider (str):  Example: openai.
            model (str):  Example: whisper-1.
            per_minute (str): US dollars per minute of audio. Example: 0.006.
            min_bytes_per_second (int): Not used since 2026-12-04, when a hold began to read the duration from the file's
                headers. Kept so clients that read it do not break. Example: 800.
            source (str):
            checked (datetime.date):
            confirmed (bool): False when the price is an estimate. A call under a dollar limit on an unconfirmed price is
                refused.
            translations (bool | Unset): The model also serves `POST /v1/audio/translations`.
    """

    provider: str
    model: str
    per_minute: str
    min_bytes_per_second: int
    source: str
    checked: datetime.date
    confirmed: bool
    translations: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        per_minute = self.per_minute

        min_bytes_per_second = self.min_bytes_per_second

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        translations = self.translations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "per_minute": per_minute,
                "min_bytes_per_second": min_bytes_per_second,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if translations is not UNSET:
            field_dict["translations"] = translations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        model = d.pop("model")

        per_minute = d.pop("per_minute")

        min_bytes_per_second = d.pop("min_bytes_per_second")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        translations = d.pop("translations", UNSET)

        pricing_transcription = cls(
            provider=provider,
            model=model,
            per_minute=per_minute,
            min_bytes_per_second=min_bytes_per_second,
            source=source,
            checked=checked,
            confirmed=confirmed,
            translations=translations,
        )

        pricing_transcription.additional_properties = d
        return pricing_transcription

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
