from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.morse_routing import MorseRouting
    from ..models.open_router_routing import OpenRouterRouting


T = TypeVar("T", bound="ModelRoutingOptions")


@_attrs_define
class ModelRoutingOptions:
    """Preferences for one provider, on a model request only. A project's
    `routing.models` refuses it. While the `openrouter-routing-options` flag is
    off, `provider.options.openrouter` returns 400 with `param` `provider.options`.
    `provider.options.morse` needs no feature flag.

        Attributes:
            openrouter (OpenRouterRouting | Unset): OpenRouter's own provider routing preferences
                (https://openrouter.ai/docs/guides/routing/provider-selection.md), sent
                to OpenRouter as its `provider` object. `order`, `only` and `ignore`
                name OpenRouter's upstream providers. When this is set, only the
                `openrouter` provider may serve the call: when the route has no
                OpenRouter key that can serve it, the call returns 422
                `no_provider_key` with `param` `provider.options.openrouter`, and no
                provider is called.

                Meadow's limits stay on top. `provider.max_price` (or the project's)
                lowers `max_price.prompt` and `max_price.completion` where it is lower.
                Under zero data retention, Meadow writes `zdr: true` and
                `data_collection: "deny"` after these preferences, so they cannot be
                turned off. `zdr` and `data_collection` are not fields here, and any
                field not listed returns 400.
            morse (MorseRouting | Unset): Morse's own privacy and routing preferences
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
    """

    openrouter: OpenRouterRouting | Unset = UNSET
    morse: MorseRouting | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        openrouter: dict[str, Any] | Unset = UNSET
        if not isinstance(self.openrouter, Unset):
            openrouter = self.openrouter.to_dict()

        morse: dict[str, Any] | Unset = UNSET
        if not isinstance(self.morse, Unset):
            morse = self.morse.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if openrouter is not UNSET:
            field_dict["openrouter"] = openrouter
        if morse is not UNSET:
            field_dict["morse"] = morse

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.morse_routing import MorseRouting  # noqa: PLC0415
        from ..models.open_router_routing import OpenRouterRouting  # noqa: PLC0415

        d = dict(src_dict)
        _openrouter = d.pop("openrouter", UNSET)
        openrouter: OpenRouterRouting | Unset
        if isinstance(_openrouter, Unset):
            openrouter = UNSET
        else:
            openrouter = OpenRouterRouting.from_dict(_openrouter)

        _morse = d.pop("morse", UNSET)
        morse: MorseRouting | Unset
        if isinstance(_morse, Unset):
            morse = UNSET
        else:
            morse = MorseRouting.from_dict(_morse)

        model_routing_options = cls(
            openrouter=openrouter,
            morse=morse,
        )

        return model_routing_options
