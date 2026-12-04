from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.open_router_routing_quantizations_item import OpenRouterRoutingQuantizationsItem
from ..models.open_router_routing_sort import OpenRouterRoutingSort
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.open_router_routing_max_price import OpenRouterRoutingMaxPrice


T = TypeVar("T", bound="OpenRouterRouting")


@_attrs_define
class OpenRouterRouting:
    """OpenRouter's own provider routing preferences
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

        Attributes:
            order (list[str] | Unset): OpenRouter providers to try first, in this order.
            only (list[str] | Unset): The only OpenRouter providers to use.
            ignore (list[str] | Unset): OpenRouter providers never to use.
            sort (OpenRouterRoutingSort | Unset):
            max_price (OpenRouterRoutingMaxPrice | Unset): The most an upstream provider may charge. `prompt` and
                `completion` are US dollars per million tokens, `request` per request and `image` per image. A number, or a
                string holding one.
            require_parameters (bool | Unset): Use only upstream providers that support every parameter in the request.
            quantizations (list[OpenRouterRoutingQuantizationsItem] | Unset):
            allow_fallbacks (bool | Unset): OpenRouter's own fallback between its upstream providers. Meadow's
                `allow_fallbacks` above is separate.
    """

    order: list[str] | Unset = UNSET
    only: list[str] | Unset = UNSET
    ignore: list[str] | Unset = UNSET
    sort: OpenRouterRoutingSort | Unset = UNSET
    max_price: OpenRouterRoutingMaxPrice | Unset = UNSET
    require_parameters: bool | Unset = UNSET
    quantizations: list[OpenRouterRoutingQuantizationsItem] | Unset = UNSET
    allow_fallbacks: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order

        only: list[str] | Unset = UNSET
        if not isinstance(self.only, Unset):
            only = self.only

        ignore: list[str] | Unset = UNSET
        if not isinstance(self.ignore, Unset):
            ignore = self.ignore

        sort: str | Unset = UNSET
        if not isinstance(self.sort, Unset):
            sort = self.sort.value

        max_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.max_price, Unset):
            max_price = self.max_price.to_dict()

        require_parameters = self.require_parameters

        quantizations: list[str] | Unset = UNSET
        if not isinstance(self.quantizations, Unset):
            quantizations = []
            for quantizations_item_data in self.quantizations:
                quantizations_item = quantizations_item_data.value
                quantizations.append(quantizations_item)

        allow_fallbacks = self.allow_fallbacks

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if order is not UNSET:
            field_dict["order"] = order
        if only is not UNSET:
            field_dict["only"] = only
        if ignore is not UNSET:
            field_dict["ignore"] = ignore
        if sort is not UNSET:
            field_dict["sort"] = sort
        if max_price is not UNSET:
            field_dict["max_price"] = max_price
        if require_parameters is not UNSET:
            field_dict["require_parameters"] = require_parameters
        if quantizations is not UNSET:
            field_dict["quantizations"] = quantizations
        if allow_fallbacks is not UNSET:
            field_dict["allow_fallbacks"] = allow_fallbacks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_router_routing_max_price import OpenRouterRoutingMaxPrice  # noqa: PLC0415

        d = dict(src_dict)
        order = cast(list[str], d.pop("order", UNSET))

        only = cast(list[str], d.pop("only", UNSET))

        ignore = cast(list[str], d.pop("ignore", UNSET))

        _sort = d.pop("sort", UNSET)
        sort: OpenRouterRoutingSort | Unset
        if isinstance(_sort, Unset):
            sort = UNSET
        else:
            sort = OpenRouterRoutingSort(_sort)

        _max_price = d.pop("max_price", UNSET)
        max_price: OpenRouterRoutingMaxPrice | Unset
        if isinstance(_max_price, Unset):
            max_price = UNSET
        else:
            max_price = OpenRouterRoutingMaxPrice.from_dict(_max_price)

        require_parameters = d.pop("require_parameters", UNSET)

        _quantizations = d.pop("quantizations", UNSET)
        quantizations: list[OpenRouterRoutingQuantizationsItem] | Unset = UNSET
        if _quantizations is not UNSET:
            quantizations = []
            for quantizations_item_data in _quantizations:
                quantizations_item = OpenRouterRoutingQuantizationsItem(quantizations_item_data)

                quantizations.append(quantizations_item)

        allow_fallbacks = d.pop("allow_fallbacks", UNSET)

        open_router_routing = cls(
            order=order,
            only=only,
            ignore=ignore,
            sort=sort,
            max_price=max_price,
            require_parameters=require_parameters,
            quantizations=quantizations,
            allow_fallbacks=allow_fallbacks,
        )

        return open_router_routing
