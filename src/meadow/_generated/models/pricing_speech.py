from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingSpeech")


@_attrs_define
class PricingSpeech:
    """The per-character or per-request price of one text to speech model.

    Attributes:
        provider (str):  Example: openai.
        model (str):  Example: tts-1.
        max_characters (int): The longest `input` the provider takes. Example: 4000.
        source (str):
        checked (datetime.date):
        confirmed (bool):
        per_million_characters (str | Unset): US dollars per million input characters. Example: 15.
        per_request (str | Unset): US dollars per request, for providers that bill flat per speech call. Example: 0.01.
    """

    provider: str
    model: str
    max_characters: int
    source: str
    checked: datetime.date
    confirmed: bool
    per_million_characters: str | Unset = UNSET
    per_request: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        max_characters = self.max_characters

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        per_million_characters = self.per_million_characters

        per_request = self.per_request

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "max_characters": max_characters,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if per_million_characters is not UNSET:
            field_dict["per_million_characters"] = per_million_characters
        if per_request is not UNSET:
            field_dict["per_request"] = per_request

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        model = d.pop("model")

        max_characters = d.pop("max_characters")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        per_million_characters = d.pop("per_million_characters", UNSET)

        per_request = d.pop("per_request", UNSET)

        pricing_speech = cls(
            provider=provider,
            model=model,
            max_characters=max_characters,
            source=source,
            checked=checked,
            confirmed=confirmed,
            per_million_characters=per_million_characters,
            per_request=per_request,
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
