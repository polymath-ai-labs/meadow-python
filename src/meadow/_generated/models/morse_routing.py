from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.morse_routing_min_privacy import MorseRoutingMinPrivacy
from ..models.morse_routing_quantizations_item import MorseRoutingQuantizationsItem
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.morse_routing_max_price import MorseRoutingMaxPrice


T = TypeVar("T", bound="MorseRouting")


@_attrs_define
class MorseRouting:
    """Morse's own privacy and routing preferences
    (https://trymorse.ai/inference/docs/privacy-tiers and
    https://trymorse.ai/inference/docs/provider-routing), sent to Morse as
    its `provider` object. When this is set, only the `morse` provider may
    serve the call: when the route has no Morse key that can serve it, the
    call returns 422 `no_provider_key` with `param` `provider.options.morse`,
    and no provider is called.

    Meadow's limits stay on top. `provider.max_price` (or the project's)
    lowers `max_price.prompt` and `max_price.completion` where it is lower.
    Under zero data retention, Meadow raises `min_privacy` to at least
    `private` (keeping `tee` when requested). Any field not listed returns 400.

        Attributes:
            min_privacy (MorseRoutingMinPrivacy | Unset): Minimum privacy tier Morse may serve the request on: `anon`,
                `private` (zero data retention) or `tee` (attested hardware enclave).
            allow_fallbacks (bool | Unset): Morse's own fallback across tiers. Meadow's `allow_fallbacks` above is separate.
            max_price (MorseRoutingMaxPrice | Unset): The most a serving tier may cost, in US dollars per million tokens. A
                number, or a string holding one.
            quantizations (list[MorseRoutingQuantizationsItem] | Unset):
    """

    min_privacy: MorseRoutingMinPrivacy | Unset = UNSET
    allow_fallbacks: bool | Unset = UNSET
    max_price: MorseRoutingMaxPrice | Unset = UNSET
    quantizations: list[MorseRoutingQuantizationsItem] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        min_privacy: str | Unset = UNSET
        if not isinstance(self.min_privacy, Unset):
            min_privacy = self.min_privacy.value

        allow_fallbacks = self.allow_fallbacks

        max_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.max_price, Unset):
            max_price = self.max_price.to_dict()

        quantizations: list[str] | Unset = UNSET
        if not isinstance(self.quantizations, Unset):
            quantizations = []
            for quantizations_item_data in self.quantizations:
                quantizations_item = quantizations_item_data.value
                quantizations.append(quantizations_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if min_privacy is not UNSET:
            field_dict["min_privacy"] = min_privacy
        if allow_fallbacks is not UNSET:
            field_dict["allow_fallbacks"] = allow_fallbacks
        if max_price is not UNSET:
            field_dict["max_price"] = max_price
        if quantizations is not UNSET:
            field_dict["quantizations"] = quantizations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.morse_routing_max_price import MorseRoutingMaxPrice  # noqa: PLC0415

        d = dict(src_dict)
        _min_privacy = d.pop("min_privacy", UNSET)
        min_privacy: MorseRoutingMinPrivacy | Unset
        if isinstance(_min_privacy, Unset):
            min_privacy = UNSET
        else:
            min_privacy = MorseRoutingMinPrivacy(_min_privacy)

        allow_fallbacks = d.pop("allow_fallbacks", UNSET)

        _max_price = d.pop("max_price", UNSET)
        max_price: MorseRoutingMaxPrice | Unset
        if isinstance(_max_price, Unset):
            max_price = UNSET
        else:
            max_price = MorseRoutingMaxPrice.from_dict(_max_price)

        _quantizations = d.pop("quantizations", UNSET)
        quantizations: list[MorseRoutingQuantizationsItem] | Unset = UNSET
        if _quantizations is not UNSET:
            quantizations = []
            for quantizations_item_data in _quantizations:
                quantizations_item = MorseRoutingQuantizationsItem(quantizations_item_data)

                quantizations.append(quantizations_item)

        morse_routing = cls(
            min_privacy=min_privacy,
            allow_fallbacks=allow_fallbacks,
            max_price=max_price,
            quantizations=quantizations,
        )

        return morse_routing
