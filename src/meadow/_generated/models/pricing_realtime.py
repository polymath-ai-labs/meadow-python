from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_realtime_tiers_item import PricingRealtimeTiersItem


T = TypeVar("T", bound="PricingRealtime")


@_attrs_define
class PricingRealtime:
    """The price of one model on one socket API. Token rates are US dollars per million tokens; minute rates US dollars per
    minute. A row with `per_minute` is billed by the minute and its token rates are unused.

        Attributes:
            provider (str):  Example: openai.
            api (str): The socket API: `realtime`, `responses`, `live`, `tts` or `listen`; or `transcription`, an input
                audio transcription model a `realtime` session may name in `session.update`, with no socket of its own. Example:
                realtime.
            model (str):  Example: gpt-realtime.
            ceiling_per_minute (str): What Meadow holds for each minute a session may stay open, and charges for a minute it
                cannot measure. On a `transcription` row, per minute of audio sent for transcription. Example: 1.00.
            source (str):
            checked (datetime.date):
            confirmed (bool):
            context_window (int | Unset): The most input tokens one response of the model reads. Every `responses` row has
                it: Meadow holds it for a continued response whose size it does not know and for a response that names a file.
                The OpenAI `realtime` rows have it too: under a dollar limit Meadow holds it for each `response.create` of a
                voice session.
            per_minute (str | Unset):
            per_text_input (str | Unset): US dollars for each text input a caller sends a `realtime` voice session, on top
                of its other rates. Meadow counts each `conversation.item.create` as one text input, and each item in the
                `input` of a `response.create`. Under a dollar limit each is held before it is sent. Example: 0.004.
            text_input (str | Unset):
            cached_input (str | Unset): A cached text token, and a cached audio or image token on a row without
                `cached_audio_input` or `cached_image_input`.
            text_output (str | Unset):
            audio_input (str | Unset):
            cached_audio_input (str | Unset): A cached audio input token.
            audio_output (str | Unset):
            image_input (str | Unset): An image input token. A row without it bills an image token at `text_input`.
            cached_image_input (str | Unset): A cached image input token.
            tiers (list[PricingRealtimeTiersItem] | Unset): Long prompt tiers, in rising order of `min_prompt_tokens`. A
                response whose prompt, cached tokens included, reaches a tier's `min_prompt_tokens` bills all its text input,
                cached input and text output at that tier's rates.
    """

    provider: str
    api: str
    model: str
    ceiling_per_minute: str
    source: str
    checked: datetime.date
    confirmed: bool
    context_window: int | Unset = UNSET
    per_minute: str | Unset = UNSET
    per_text_input: str | Unset = UNSET
    text_input: str | Unset = UNSET
    cached_input: str | Unset = UNSET
    text_output: str | Unset = UNSET
    audio_input: str | Unset = UNSET
    cached_audio_input: str | Unset = UNSET
    audio_output: str | Unset = UNSET
    image_input: str | Unset = UNSET
    cached_image_input: str | Unset = UNSET
    tiers: list[PricingRealtimeTiersItem] | Unset = UNSET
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

        context_window = self.context_window

        per_minute = self.per_minute

        per_text_input = self.per_text_input

        text_input = self.text_input

        cached_input = self.cached_input

        text_output = self.text_output

        audio_input = self.audio_input

        cached_audio_input = self.cached_audio_input

        audio_output = self.audio_output

        image_input = self.image_input

        cached_image_input = self.cached_image_input

        tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tiers, Unset):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)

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
        if context_window is not UNSET:
            field_dict["context_window"] = context_window
        if per_minute is not UNSET:
            field_dict["per_minute"] = per_minute
        if per_text_input is not UNSET:
            field_dict["per_text_input"] = per_text_input
        if text_input is not UNSET:
            field_dict["text_input"] = text_input
        if cached_input is not UNSET:
            field_dict["cached_input"] = cached_input
        if text_output is not UNSET:
            field_dict["text_output"] = text_output
        if audio_input is not UNSET:
            field_dict["audio_input"] = audio_input
        if cached_audio_input is not UNSET:
            field_dict["cached_audio_input"] = cached_audio_input
        if audio_output is not UNSET:
            field_dict["audio_output"] = audio_output
        if image_input is not UNSET:
            field_dict["image_input"] = image_input
        if cached_image_input is not UNSET:
            field_dict["cached_image_input"] = cached_image_input
        if tiers is not UNSET:
            field_dict["tiers"] = tiers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_realtime_tiers_item import PricingRealtimeTiersItem  # noqa: PLC0415

        d = dict(src_dict)
        provider = d.pop("provider")

        api = d.pop("api")

        model = d.pop("model")

        ceiling_per_minute = d.pop("ceiling_per_minute")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        context_window = d.pop("context_window", UNSET)

        per_minute = d.pop("per_minute", UNSET)

        per_text_input = d.pop("per_text_input", UNSET)

        text_input = d.pop("text_input", UNSET)

        cached_input = d.pop("cached_input", UNSET)

        text_output = d.pop("text_output", UNSET)

        audio_input = d.pop("audio_input", UNSET)

        cached_audio_input = d.pop("cached_audio_input", UNSET)

        audio_output = d.pop("audio_output", UNSET)

        image_input = d.pop("image_input", UNSET)

        cached_image_input = d.pop("cached_image_input", UNSET)

        _tiers = d.pop("tiers", UNSET)
        tiers: list[PricingRealtimeTiersItem] | Unset = UNSET
        if _tiers is not UNSET:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = PricingRealtimeTiersItem.from_dict(tiers_item_data)

                tiers.append(tiers_item)

        pricing_realtime = cls(
            provider=provider,
            api=api,
            model=model,
            ceiling_per_minute=ceiling_per_minute,
            source=source,
            checked=checked,
            confirmed=confirmed,
            context_window=context_window,
            per_minute=per_minute,
            per_text_input=per_text_input,
            text_input=text_input,
            cached_input=cached_input,
            text_output=text_output,
            audio_input=audio_input,
            cached_audio_input=cached_audio_input,
            audio_output=audio_output,
            image_input=image_input,
            cached_image_input=cached_image_input,
            tiers=tiers,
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
