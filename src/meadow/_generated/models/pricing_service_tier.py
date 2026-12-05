from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_tier import PricingTier


T = TypeVar("T", bound="PricingServiceTier")


@_attrs_define
class PricingServiceTier:
    """Prices for the provider's service tiers named in `names`, used when the provider says one of them served the call.

    Attributes:
        names (list[str]):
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
        tiers (list[PricingTier] | Unset):
    """

    names: list[str]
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
    tiers: list[PricingTier] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        names = self.names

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
                "names": names,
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
        if tiers is not UNSET:
            field_dict["tiers"] = tiers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_tier import PricingTier  # noqa: PLC0415

        d = dict(src_dict)
        names = cast(list[str], d.pop("names"))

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

        _tiers = d.pop("tiers", UNSET)
        tiers: list[PricingTier] | Unset = UNSET
        if _tiers is not UNSET:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = PricingTier.from_dict(tiers_item_data)

                tiers.append(tiers_item)

        pricing_service_tier = cls(
            names=names,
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
            tiers=tiers,
        )

        pricing_service_tier.additional_properties = d
        return pricing_service_tier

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
