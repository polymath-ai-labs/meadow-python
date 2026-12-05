from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pricing_model_endpoint import PricingModelEndpoint
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_rates import PricingRates
    from ..models.pricing_service_tier import PricingServiceTier
    from ..models.pricing_tier import PricingTier


T = TypeVar("T", bound="PricingModel")


@_attrs_define
class PricingModel:
    """The prices of one model at one provider.

    Attributes:
        provider (str):  Example: anthropic.
        model (str):  Example: claude-haiku-4-5.
        source (str): The provider page the price was read from.
        checked (datetime.date): The day the entry was read from that page.
        confirmed (bool): False when no call has been compared with the provider's bill.
        input_ (str | Unset):  Example: 1.
        output (str | Unset):  Example: 5.
        cache_read (str | Unset):  Example: 0.10.
        cache_write (str | Unset): A 5 minute cache write. Example: 1.25.
        cache_write_long (str | Unset): A 1 hour cache write. Example: 2.
        audio_input (str | Unset): An audio input token. Left out when the provider prints no audio rate; a call with
            audio tokens then has no cost.
        audio_output (str | Unset): An audio output token, on the same terms as `audio_input`.
        image_output (str | Unset): An image output token (Gemini's `IMAGE` modality). Applied only while the `model-
            image-generation` flag is on. Example: 60.
        image_input (str | Unset): An image prompt token of a multimodal embedding model (Gemini's `IMAGE` modality).
            Left out when the provider prints no image rate. Example: 0.45.
        video_input (str | Unset): A video prompt token of a multimodal embedding model (`VIDEO`), on the same terms as
            `image_input`. Example: 12.
        document_input (str | Unset): A document (PDF) prompt token of a multimodal embedding model (`DOCUMENT`), on the
            same terms as `image_input`.
        endpoint (PricingModelEndpoint | Unset): Set to `regional` on a Bedrock price for a model id with a geographic
            or regional inference profile (`us.`, `eu.` and the like), and on a Vertex price for a call to a region other
            than `global`. Left out on the price for a `global.` Bedrock model id, on the Vertex price for the `global`
            region, and on every other provider.
        tiers (list[PricingTier] | Unset):
        fast (PricingRates | Unset): Token prices in US dollars per million tokens. A rate the provider does not sell is
            left out.
        off_peak (PricingRates | Unset): Token prices in US dollars per million tokens. A rate the provider does not
            sell is left out.
        service_tiers (list[PricingServiceTier] | Unset):
        from_ (datetime.date | Unset): The price applies from this day.
        until (datetime.date | Unset): The price applies until this day.
    """

    provider: str
    model: str
    source: str
    checked: datetime.date
    confirmed: bool
    input_: str | Unset = UNSET
    output: str | Unset = UNSET
    cache_read: str | Unset = UNSET
    cache_write: str | Unset = UNSET
    cache_write_long: str | Unset = UNSET
    audio_input: str | Unset = UNSET
    audio_output: str | Unset = UNSET
    image_output: str | Unset = UNSET
    image_input: str | Unset = UNSET
    video_input: str | Unset = UNSET
    document_input: str | Unset = UNSET
    endpoint: PricingModelEndpoint | Unset = UNSET
    tiers: list[PricingTier] | Unset = UNSET
    fast: PricingRates | Unset = UNSET
    off_peak: PricingRates | Unset = UNSET
    service_tiers: list[PricingServiceTier] | Unset = UNSET
    from_: datetime.date | Unset = UNSET
    until: datetime.date | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        input_ = self.input_

        output = self.output

        cache_read = self.cache_read

        cache_write = self.cache_write

        cache_write_long = self.cache_write_long

        audio_input = self.audio_input

        audio_output = self.audio_output

        image_output = self.image_output

        image_input = self.image_input

        video_input = self.video_input

        document_input = self.document_input

        endpoint: str | Unset = UNSET
        if not isinstance(self.endpoint, Unset):
            endpoint = self.endpoint.value

        tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tiers, Unset):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)

        fast: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fast, Unset):
            fast = self.fast.to_dict()

        off_peak: dict[str, Any] | Unset = UNSET
        if not isinstance(self.off_peak, Unset):
            off_peak = self.off_peak.to_dict()

        service_tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.service_tiers, Unset):
            service_tiers = []
            for service_tiers_item_data in self.service_tiers:
                service_tiers_item = service_tiers_item_data.to_dict()
                service_tiers.append(service_tiers_item)

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        until: str | Unset = UNSET
        if not isinstance(self.until, Unset):
            until = self.until.isoformat()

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
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output
        if cache_read is not UNSET:
            field_dict["cache_read"] = cache_read
        if cache_write is not UNSET:
            field_dict["cache_write"] = cache_write
        if cache_write_long is not UNSET:
            field_dict["cache_write_long"] = cache_write_long
        if audio_input is not UNSET:
            field_dict["audio_input"] = audio_input
        if audio_output is not UNSET:
            field_dict["audio_output"] = audio_output
        if image_output is not UNSET:
            field_dict["image_output"] = image_output
        if image_input is not UNSET:
            field_dict["image_input"] = image_input
        if video_input is not UNSET:
            field_dict["video_input"] = video_input
        if document_input is not UNSET:
            field_dict["document_input"] = document_input
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if tiers is not UNSET:
            field_dict["tiers"] = tiers
        if fast is not UNSET:
            field_dict["fast"] = fast
        if off_peak is not UNSET:
            field_dict["off_peak"] = off_peak
        if service_tiers is not UNSET:
            field_dict["service_tiers"] = service_tiers
        if from_ is not UNSET:
            field_dict["from"] = from_
        if until is not UNSET:
            field_dict["until"] = until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_rates import PricingRates  # noqa: PLC0415
        from ..models.pricing_service_tier import PricingServiceTier  # noqa: PLC0415
        from ..models.pricing_tier import PricingTier  # noqa: PLC0415

        d = dict(src_dict)
        provider = d.pop("provider")

        model = d.pop("model")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        input_ = d.pop("input", UNSET)

        output = d.pop("output", UNSET)

        cache_read = d.pop("cache_read", UNSET)

        cache_write = d.pop("cache_write", UNSET)

        cache_write_long = d.pop("cache_write_long", UNSET)

        audio_input = d.pop("audio_input", UNSET)

        audio_output = d.pop("audio_output", UNSET)

        image_output = d.pop("image_output", UNSET)

        image_input = d.pop("image_input", UNSET)

        video_input = d.pop("video_input", UNSET)

        document_input = d.pop("document_input", UNSET)

        _endpoint = d.pop("endpoint", UNSET)
        endpoint: PricingModelEndpoint | Unset
        if isinstance(_endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = PricingModelEndpoint(_endpoint)

        _tiers = d.pop("tiers", UNSET)
        tiers: list[PricingTier] | Unset = UNSET
        if _tiers is not UNSET:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = PricingTier.from_dict(tiers_item_data)

                tiers.append(tiers_item)

        _fast = d.pop("fast", UNSET)
        fast: PricingRates | Unset
        if isinstance(_fast, Unset):
            fast = UNSET
        else:
            fast = PricingRates.from_dict(_fast)

        _off_peak = d.pop("off_peak", UNSET)
        off_peak: PricingRates | Unset
        if isinstance(_off_peak, Unset):
            off_peak = UNSET
        else:
            off_peak = PricingRates.from_dict(_off_peak)

        _service_tiers = d.pop("service_tiers", UNSET)
        service_tiers: list[PricingServiceTier] | Unset = UNSET
        if _service_tiers is not UNSET:
            service_tiers = []
            for service_tiers_item_data in _service_tiers:
                service_tiers_item = PricingServiceTier.from_dict(service_tiers_item_data)

                service_tiers.append(service_tiers_item)

        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = datetime.date.fromisoformat(_from_)

        _until = d.pop("until", UNSET)
        until: datetime.date | Unset
        if isinstance(_until, Unset):
            until = UNSET
        else:
            until = datetime.date.fromisoformat(_until)

        pricing_model = cls(
            provider=provider,
            model=model,
            source=source,
            checked=checked,
            confirmed=confirmed,
            input_=input_,
            output=output,
            cache_read=cache_read,
            cache_write=cache_write,
            cache_write_long=cache_write_long,
            audio_input=audio_input,
            audio_output=audio_output,
            image_output=image_output,
            image_input=image_input,
            video_input=video_input,
            document_input=document_input,
            endpoint=endpoint,
            tiers=tiers,
            fast=fast,
            off_peak=off_peak,
            service_tiers=service_tiers,
            from_=from_,
            until=until,
        )

        pricing_model.additional_properties = d
        return pricing_model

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
