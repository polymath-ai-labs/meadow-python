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
    """The per-minute or per-request price of one speech to text model. A per-minute call under a dollar limit holds the
    duration its file's headers give before the call; a per-request call holds the per_request price.

        Attributes:
            provider (str):  Example: openai.
            model (str):  Example: whisper-1.
            source (str):
            checked (datetime.date):
            confirmed (bool): False when the price is an estimate. A call under a dollar limit on an unconfirmed price is
                refused.
            per_minute (str | Unset): US dollars per minute of audio. Example: 0.006.
            per_request (str | Unset): US dollars per request, for providers that bill flat per transcription call. Example:
                0.01.
            min_bytes_per_second (int | Unset): Not used since 2026-12-04, when a hold began to read the duration from the
                file's headers. Kept so clients that read it do not break. Example: 800.
            translations (bool | Unset): The model also serves `POST /v1/audio/translations`.
    """

    provider: str
    model: str
    source: str
    checked: datetime.date
    confirmed: bool
    per_minute: str | Unset = UNSET
    per_request: str | Unset = UNSET
    min_bytes_per_second: int | Unset = UNSET
    translations: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        per_minute = self.per_minute

        per_request = self.per_request

        min_bytes_per_second = self.min_bytes_per_second

        translations = self.translations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if per_minute is not UNSET:
            field_dict["per_minute"] = per_minute
        if per_request is not UNSET:
            field_dict["per_request"] = per_request
        if min_bytes_per_second is not UNSET:
            field_dict["min_bytes_per_second"] = min_bytes_per_second
        if translations is not UNSET:
            field_dict["translations"] = translations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        model = d.pop("model")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        per_minute = d.pop("per_minute", UNSET)

        per_request = d.pop("per_request", UNSET)

        min_bytes_per_second = d.pop("min_bytes_per_second", UNSET)

        translations = d.pop("translations", UNSET)

        pricing_transcription = cls(
            provider=provider,
            model=model,
            source=source,
            checked=checked,
            confirmed=confirmed,
            per_minute=per_minute,
            per_request=per_request,
            min_bytes_per_second=min_bytes_per_second,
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
