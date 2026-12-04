from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingSpeech")


@_attrs_define
class PricingSpeech:
    """The per-character price of one text to speech model.

    Attributes:
        provider (str):  Example: openai.
        model (str):  Example: tts-1.
        per_million_characters (str): US dollars per million input characters. Example: 15.
        max_characters (int): The longest `input` the provider takes. Example: 4000.
        source (str):
        checked (datetime.date):
        confirmed (bool):
    """

    provider: str
    model: str
    per_million_characters: str
    max_characters: int
    source: str
    checked: datetime.date
    confirmed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        per_million_characters = self.per_million_characters

        max_characters = self.max_characters

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "per_million_characters": per_million_characters,
                "max_characters": max_characters,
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

        per_million_characters = d.pop("per_million_characters")

        max_characters = d.pop("max_characters")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        pricing_speech = cls(
            provider=provider,
            model=model,
            per_million_characters=per_million_characters,
            max_characters=max_characters,
            source=source,
            checked=checked,
            confirmed=confirmed,
        )

        pricing_speech.additional_properties = d
        return pricing_speech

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
