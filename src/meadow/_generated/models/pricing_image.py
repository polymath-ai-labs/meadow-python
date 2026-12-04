from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_image_prices_item import PricingImagePricesItem


T = TypeVar("T", bound="PricingImage")


@_attrs_define
class PricingImage:
    """The per-image prices of one image generation model. A call holds `n` images at the dearest price its quality and
    size allow.

        Attributes:
            provider (str):  Example: openai.
            model (str):  Example: gpt-image-1-mini.
            prices (list[PricingImagePricesItem]):
            max_images (int): The largest `n`. Example: 10.
            default_response_format (str): The answer shape when `response_format` is absent: `url` or `b64_json`. Example:
                b64_json.
            source (str):
            checked (datetime.date):
            confirmed (bool): False when no call has been compared with the vendor's bill. A call on an unconfirmed price is
                charged its whole hold.
            input_ (str | Unset): The text prompt rate in US dollars per million tokens. Left out when the prompt is billed
                inside the image price. Example: 2.
            default_quality (str | Unset): What the provider uses when `quality` is absent; `auto` holds the dearest.
            default_size (str | Unset): What the provider uses when `size` is absent; `auto` holds the dearest.
            accepts_auto (bool | Unset): The model takes `auto` for quality and size.
            response_format (bool | Unset): The model takes `response_format`.
    """

    provider: str
    model: str
    prices: list[PricingImagePricesItem]
    max_images: int
    default_response_format: str
    source: str
    checked: datetime.date
    confirmed: bool
    input_: str | Unset = UNSET
    default_quality: str | Unset = UNSET
    default_size: str | Unset = UNSET
    accepts_auto: bool | Unset = UNSET
    response_format: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        prices = []
        for prices_item_data in self.prices:
            prices_item = prices_item_data.to_dict()
            prices.append(prices_item)

        max_images = self.max_images

        default_response_format = self.default_response_format

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        input_ = self.input_

        default_quality = self.default_quality

        default_size = self.default_size

        accepts_auto = self.accepts_auto

        response_format = self.response_format

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "prices": prices,
                "max_images": max_images,
                "default_response_format": default_response_format,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if input_ is not UNSET:
            field_dict["input"] = input_
        if default_quality is not UNSET:
            field_dict["default_quality"] = default_quality
        if default_size is not UNSET:
            field_dict["default_size"] = default_size
        if accepts_auto is not UNSET:
            field_dict["accepts_auto"] = accepts_auto
        if response_format is not UNSET:
            field_dict["response_format"] = response_format

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_image_prices_item import PricingImagePricesItem  # noqa: PLC0415

        d = dict(src_dict)
        provider = d.pop("provider")

        model = d.pop("model")

        prices = []
        _prices = d.pop("prices")
        for prices_item_data in _prices:
            prices_item = PricingImagePricesItem.from_dict(prices_item_data)

            prices.append(prices_item)

        max_images = d.pop("max_images")

        default_response_format = d.pop("default_response_format")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        input_ = d.pop("input", UNSET)

        default_quality = d.pop("default_quality", UNSET)

        default_size = d.pop("default_size", UNSET)

        accepts_auto = d.pop("accepts_auto", UNSET)

        response_format = d.pop("response_format", UNSET)

        pricing_image = cls(
            provider=provider,
            model=model,
            prices=prices,
            max_images=max_images,
            default_response_format=default_response_format,
            source=source,
            checked=checked,
            confirmed=confirmed,
            input_=input_,
            default_quality=default_quality,
            default_size=default_size,
            accepts_auto=accepts_auto,
            response_format=response_format,
        )

        pricing_image.additional_properties = d
        return pricing_image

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
