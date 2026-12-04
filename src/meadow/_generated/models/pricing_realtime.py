from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingRealtime")


@_attrs_define
class PricingRealtime:
    """The price of one model on one socket API. Token rates are US dollars per million tokens; minute rates US dollars per
    minute. A row with `per_minute` is billed by the minute and its token rates are unused.

        Attributes:
            provider (str):  Example: openai.
            api (str): The socket API: `realtime`, `responses`, `live` or `tts`. Example: realtime.
            model (str):  Example: gpt-realtime.
            ceiling_per_minute (str): What Meadow holds for each minute a session may stay open, and charges for a minute it
                cannot measure. Example: 1.00.
            source (str):
            checked (datetime.date):
            confirmed (bool):
            per_minute (str | Unset):
            text_input (str | Unset):
            cached_input (str | Unset):
            text_output (str | Unset):
            audio_input (str | Unset):
            audio_output (str | Unset):
    """

    provider: str
    api: str
    model: str
    ceiling_per_minute: str
    source: str
    checked: datetime.date
    confirmed: bool
    per_minute: str | Unset = UNSET
    text_input: str | Unset = UNSET
    cached_input: str | Unset = UNSET
    text_output: str | Unset = UNSET
    audio_input: str | Unset = UNSET
    audio_output: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        api = self.api

        model = self.model

        ceiling_per_minute = self.ceiling_per_minute

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        per_minute = self.per_minute

        text_input = self.text_input

        cached_input = self.cached_input

        text_output = self.text_output

        audio_input = self.audio_input

        audio_output = self.audio_output

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "api": api,
                "model": model,
                "ceiling_per_minute": ceiling_per_minute,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if per_minute is not UNSET:
            field_dict["per_minute"] = per_minute
        if text_input is not UNSET:
            field_dict["text_input"] = text_input
        if cached_input is not UNSET:
            field_dict["cached_input"] = cached_input
        if text_output is not UNSET:
            field_dict["text_output"] = text_output
        if audio_input is not UNSET:
            field_dict["audio_input"] = audio_input
        if audio_output is not UNSET:
            field_dict["audio_output"] = audio_output

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        api = d.pop("api")

        model = d.pop("model")

        ceiling_per_minute = d.pop("ceiling_per_minute")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        per_minute = d.pop("per_minute", UNSET)

        text_input = d.pop("text_input", UNSET)

        cached_input = d.pop("cached_input", UNSET)

        text_output = d.pop("text_output", UNSET)

        audio_input = d.pop("audio_input", UNSET)

        audio_output = d.pop("audio_output", UNSET)

        pricing_realtime = cls(
            provider=provider,
            api=api,
            model=model,
            ceiling_per_minute=ceiling_per_minute,
            source=source,
            checked=checked,
            confirmed=confirmed,
            per_minute=per_minute,
            text_input=text_input,
            cached_input=cached_input,
            text_output=text_output,
            audio_input=audio_input,
            audio_output=audio_output,
        )

        pricing_realtime.additional_properties = d
        return pricing_realtime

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
